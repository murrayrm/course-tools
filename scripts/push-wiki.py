#!/usr/bin/env python3
"""Copy a local course web page (course-page.wiki) to a MediaWiki wiki.

    push-wiki.py setup                      store a bot password (once)
    push-wiki.py check                      test the stored password
    push-wiki.py cds131/wi2027 --dry-run    show what would change
    push-wiki.py cds131/wi2027              show the changes, ask, then save

The page name comes from the {{Course}} block (e.g. "CDS 131, Winter 2027").
The script will not overwrite a live page that was edited on the wiki, i.e.
one that matches no version of the local file committed to git.

The password is a MediaWiki bot password, kept in the macOS Keychain.
Uses only the Python standard library.

Settings are read from course-site.json in the courses folder (--root, by
default the folder above this script):
    {"wiki": "https://wiki.example.edu"}
--wiki overrides the address. api.php, index.php and the course pages are
expected directly under it. Keep the file out of public repositories. An
optional "keychain" entry names the Keychain item that holds the password
(default "wiki-bot-password"). Below, <wiki> stands for the address.

Setup (once)
  0. Put the wiki address in course-site.json (see above).
  1. Sign in to the wiki and open <wiki>/Special:BotPasswords
  2. Create a bot password with the grant "Edit existing pages". To use
     --create, also grant "Create, edit, and move pages".
  3. Run "push-wiki.py setup". Enter the login name exactly as the wiki shows
     it (Name@botname), then paste the password at the prompts.
  4. Run "push-wiki.py check".

WARNING about the bot password's allowed IP ranges: a wiki behind a proxy
such as Cloudflare may see the proxy's address instead of yours. A range that
limits logins to your own network then blocks every login, with only the
message "The supplied credentials could not be authenticated." If that
happens, restore the default ranges (0.0.0.0/0 and ::/0).

Manual upload
  If the wiki's API will not save (for example, a TypeError for action=edit,
  a fault on the server), upload by hand. From the
  courses folder, for example for CDS 232:

  1. Check for edits made on the wiki, which pasting would overwrite:
       scripts/push-wiki.py cds232/wi2027 --dry-run
     Copy any into the local file first.
  2. Copy the file to the clipboard:
       pbcopy < cds232/wi2027/admin/course-page.wiki
  3. Open the editor (change the page name to match):
       open '<wiki>/index.php?title=CDS_232,_Winter_2027&action=edit'
  4. Select all, paste, check "Show changes", and save.
  5. Run the --dry-run again; it should say the live page matches.
  6. Commit the .wiki file.
"""

import argparse
import difflib
import http.cookiejar
import json
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

WIKI = None                             # set by load_settings()
SERVICE = "wiki-bot-password"           # Keychain item name


class Wiki:
    """A session with the MediaWiki API."""

    def __init__(self):
        jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(
            urllib.request.HTTPCookieProcessor(jar))
        # The server refuses Python's default client name.
        self.opener.addheaders = [("User-Agent", "push-wiki/1.0")]

    def call(self, **params):
        params.update(format="json", formatversion="2")
        data = urllib.parse.urlencode(params).encode()      # always POST
        with self.opener.open(f"{WIKI}/api.php", data, timeout=30) as reply:
            result = json.load(reply)
        if "error" in result:
            sys.exit(f"Wiki error in action={params['action']}: "
                     f"{result['error'].get('info', result['error'])}")
        return result

    def token(self, kind):
        reply = self.call(action="query", meta="tokens", type=kind)
        return reply["query"]["tokens"][f"{kind}token"]

    def login(self, user, password):
        reply = self.call(action="login", lgname=user, lgpassword=password,
                          lgtoken=self.token("login"))["login"]
        if reply["result"] != "Success":
            # MediaWiki gives the same reason for most bot password faults.
            sys.exit(f"Login failed: {reply.get('reason', reply['result'])}\n"
                     f"Check that {user} is exactly the login name shown on "
                     "Special:BotPasswords,\nor reset that bot password and "
                     "run setup again.")

    def read(self, title):
        """Return (text, revision info); (None, {}) if there is no page."""
        # Not prop=revisions: this server answers it with an internal error.
        reply = self.call(action="query", prop="info", titles=title,
                          curtimestamp="1")
        page = reply["query"]["pages"][0]
        if page.get("missing"):
            return None, {}
        rev = {"revid": page["lastrevid"], "now": reply["curtimestamp"]}
        query = urllib.parse.urlencode(
            {"title": title, "oldid": rev["revid"], "action": "raw"})
        with self.opener.open(f"{WIKI}/index.php?{query}", timeout=30) as raw:
            return raw.read().decode("utf-8"), rev


def load_settings(root, wiki_url=None):
    """Set the wiki address and Keychain item name from course-site.json."""
    global WIKI, SERVICE
    config = Path(root).expanduser() / "course-site.json"
    try:
        settings = json.loads(config.read_text())
        SERVICE = settings.get("keychain", SERVICE)
        WIKI = (wiki_url or settings["wiki"]).rstrip("/")
    except (OSError, ValueError, KeyError, AttributeError):
        if not wiki_url:
            sys.exit(f'set "wiki" in {config}, or use --wiki')
        WIKI = wiki_url.rstrip("/")


def security(*args, **kwargs):
    return subprocess.run(["security", *args], text=True, **kwargs)


def setup():
    """Put the bot user name and password in the Keychain."""
    print(f"Create a bot password at {WIKI}/Special:BotPasswords\n"
          "with the grants 'Edit existing pages' and 'Create, edit, and move "
          "pages'.\n")
    user = input("Bot user name (looks like Name@botname): ").strip()
    if "@" not in user:
        sys.exit("That is not a bot user name (no '@').")
    print("Paste the bot password at the prompts (it is not shown).")
    # -w last, with no value, makes `security` prompt, so the password is
    # never on a command line or in the shell history.
    if security("add-generic-password", "-U", "-s", SERVICE, "-a", user,
                "-w").returncode:
        sys.exit("Could not save to the Keychain.")
    wiki = Wiki()
    wiki.login(*credentials())
    print("Saved, and the login works.")


def credentials():
    item = security("find-generic-password", "-s", SERVICE,
                    capture_output=True)
    match = re.search(r'"acct"<blob>="(.*)"', item.stdout)
    if item.returncode or not match:
        sys.exit("No stored password. Run: push-wiki.py setup")
    user = match.group(1)
    secret = security("find-generic-password", "-s", SERVICE, "-a", user,
                      "-w", capture_output=True, check=True)
    return user, secret.stdout.rstrip("\n")


def find_page(arg):
    """Accept a .wiki file or a term folder such as cds131/wi2027."""
    path = Path(arg)
    if path.is_dir():
        path = path / "admin" / "course-page.wiki"
    if not path.is_file():
        sys.exit(f"No such file: {path}")
    return path.resolve()


def page_title(text):
    fields = dict(re.findall(r"^\|(Course number|Term|Year)=(.*?)\s*$",
                             text, re.M))
    if len(fields) != 3:
        sys.exit("No {{Course}} block with number, term and year; use --title.")
    return f"{fields['Course number']}, {fields['Term']} {fields['Year']}"


def normalize(text):
    """MediaWiki drops trailing white space when it saves a page."""
    return text.replace("\r\n", "\n").rstrip()


def in_history(path, text):
    """Is `text` some committed version of the file?"""
    def git(*args):
        return subprocess.run(["git", "-C", str(path.parent), *args],
                              capture_output=True, text=True)
    for commit in git("log", "--format=%H", "--", path.name).stdout.split():
        old = git("show", f"{commit}:./{path.name}")
        if old.returncode == 0 and normalize(old.stdout) == text:
            return True
    return False


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("page", help="'setup', 'check', a term folder, or a .wiki file")
    parser.add_argument("--dry-run", action="store_true",
                        help="show the changes only (no password needed)")
    parser.add_argument("--wiki",
                        help="wiki address (overrides course-site.json)")
    parser.add_argument("--root", default=Path(__file__).resolve().parents[1],
                        help="folder that holds course-site.json")
    parser.add_argument("--title", help="wiki page name")
    parser.add_argument("--summary", default="Update from local copy",
                        help="edit summary")
    parser.add_argument("--create", action="store_true",
                        help="allow creating a new page")
    parser.add_argument("--overwrite", action="store_true",
                        help="replace the page even if it was edited on the wiki")
    args = parser.parse_args()
    load_settings(args.root, args.wiki)

    if args.page == "setup":
        return setup()
    if args.page == "check":
        Wiki().login(*credentials())
        print("The login works.")
        return

    path = find_page(args.page)
    local = normalize(path.read_text(encoding="utf-8"))
    title = args.title or page_title(local)

    wiki = Wiki()
    live, rev = wiki.read(title)
    print(f"Page: {title}\nFile: {path}")

    if live is None:
        if not (args.create or args.dry_run):
            sys.exit("That page does not exist. Use --create to make it.")
        print("The page does not exist yet.")
    elif normalize(live) == local:
        print("The live page already matches the local copy.")
        return
    else:
        print("\n".join(difflib.unified_diff(
            normalize(live).splitlines(), local.splitlines(),
            "live", "local", lineterm="")))
        if not in_history(path, normalize(live)):
            print("\nWARNING: the live page matches no committed version of "
                  "this file, so it may hold\nedits made on the wiki. Lines "
                  "marked '-' above would be lost.")
            if not (args.overwrite or args.dry_run):
                sys.exit("Nothing saved. Copy those edits into the local file, "
                         "or use --overwrite.")

    if args.dry_run:
        print("\nDry run: nothing saved.")
        return
    if input(f"\nSave to {WIKI}? [y/N] ").strip().lower() != "y":
        sys.exit("Nothing saved.")

    wiki.login(*credentials())
    edit = dict(action="edit", title=title, text=local, summary=args.summary,
                **{"assert": "user"})        # fail rather than edit logged out
    if live is None:
        edit["createonly"] = "1"
    else:                                    # detect edits made meanwhile
        edit.update(nocreate="1", baserevid=rev["revid"],
                    starttimestamp=rev["now"])
    edit["token"] = wiki.token("csrf")       # must be the last parameter
    result = wiki.call(**edit)["edit"]
    if result["result"] != "Success":
        sys.exit(f"Not saved: {result}")

    saved, _ = wiki.read(title)
    if normalize(saved) != local:
        print("Saved, but the live text differs from the local file; check it.")
    url = f"{WIKI}/{urllib.parse.quote(title.replace(' ', '_'), safe=',')}"
    print(f"Saved: {url}\nNow commit the local copy, so the next run can tell "
          "that the live page came from it.")


if __name__ == "__main__":
    main()
