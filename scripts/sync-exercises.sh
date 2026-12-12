#!/bin/sh
# Copy exercises.sty from its main copy into this repository.  Edit the main
# copy only; changes made to the copy here are overwritten.
#
#   scripts/sync-exercises.sh           update the copy
#   scripts/sync-exercises.sh --check   fail if the staged copy is out of date
#
# The main copy is $EXERCISES_STY, or ~/lib/tex/exercises.sty.

src="${EXERCISES_STY:-$HOME/lib/tex/exercises.sty}"
dst=plugins/latex-problems/skills/latex-problem/exercises.sty
cd "$(git rev-parse --show-toplevel)" || exit 1

if [ ! -f "$src" ]; then
  # Contributors without the main copy can still commit.
  echo "sync-exercises: $src not found; nothing to compare" >&2
  [ "$1" = "--check" ]
  exit
fi

if [ "$1" = "--check" ]; then
  git show ":$dst" 2>/dev/null | cmp -s - "$src" && exit 0
  echo "exercises.sty differs from $src.  Run:" >&2
  echo "  scripts/sync-exercises.sh && git add $dst" >&2
  exit 1
fi

cp "$src" "$dst" && echo "copied $src to $dst"
