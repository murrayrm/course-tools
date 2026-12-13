#!/bin/sh
# Keep files copied from another repository in step with it.  Edit the main
# copies only; changes made to the copies here are overwritten.
#
#   scripts/sync-exercises.sh                update the copies
#   scripts/sync-exercises.sh --check        (pre-commit) fail unless each main
#                                            file is committed and the staged
#                                            copy matches it
#   scripts/sync-exercises.sh --check-push   (pre-push) also fail unless each
#                                            main file has been pushed and the
#                                            commits being pushed match it
#
# The main copies are in $SYNC_TEXDIR, or ~/lib/tex.  Each line of FILES is
# "path in the main repository:path of the copy here".

FILES="exercises.sty:plugins/latex-problems/skills/latex-problem/exercises.sty"

texdir="${SYNC_TEXDIR:-$HOME/lib/tex}"
mode="$1"
cd "$(git rev-parse --show-toplevel)" || exit 1

# git on the main repository.  Hooks set GIT_DIR and friends, which would
# otherwise point these commands back at this repository.
texgit() {
  (unset $(git rev-parse --local-env-vars); git -C "$texdir" "$@")
}

if [ ! -d "$texdir" ]; then
  # Contributors without the main copies can still commit and push.
  echo "sync-exercises: $texdir not found; nothing to compare" >&2
  [ -n "$mode" ]
  exit
fi

# For --check-push, git lists the refs being pushed on standard input.
pushed=""
if [ "$mode" = "--check-push" ]; then
  while read -r _ sha _ _; do
    case "$sha" in
      *[!0]*) pushed="$pushed $sha" ;;	# all zeros: a deleted branch
    esac
  done
fi

status=0
fail() {
  echo "sync-exercises: $*" >&2
  status=1
}

for entry in $FILES; do
  src="${entry%%:*}"
  dst="${entry#*:}"

  if ! texgit cat-file -e "HEAD:./$src" 2>/dev/null; then
    fail "$src is not committed in $texdir"
    continue
  fi

  if [ -z "$mode" ]; then
    # Copy the committed version, never unfinished edits.
    texgit show "HEAD:./$src" >"$dst" && echo "copied $src to $dst"
    texgit diff --quiet HEAD -- "$src" ||
      echo "note: uncommitted changes to $src were not copied" >&2
    continue
  fi

  if ! texgit diff --quiet HEAD -- "$src"; then
    fail "$src has uncommitted changes in $texdir"
  fi

  main=$(texgit rev-parse "HEAD:./$src")
  if [ "$mode" = "--check" ]; then
    [ "$(git rev-parse -q --verify ":$dst")" = "$main" ] ||
      fail "the staged copy of $src is out of date.  Run:
  scripts/sync-exercises.sh && git add $dst"
  else
    upstream=$(texgit rev-parse -q --verify "@{upstream}:./$src") ||
      upstream=""
    [ "$upstream" = "$main" ] ||
      fail "$src has not been pushed from $texdir"
    for sha in $pushed; do
      [ "$(git rev-parse -q --verify "$sha:$dst")" = "$main" ] ||
        fail "the copy of $src in ${sha} does not match the main copy"
    done
  fi
done

exit $status
