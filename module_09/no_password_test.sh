#!/usr/bin/env bash
# Is any temporary password left in these files?
#
#   bash module_09/no_password_test.sh <file> [<file> ...]
#
# Found one: prints the file name and the line number, exits 1.
# Found none: prints "no matches", exits 0.
#
# It never prints the matched text. why: this runs inside Claude Code, so whatever it prints
# goes to the model, and the password reaching the model is the leak this module fixes.

# A temporary password: a capital word, a dash, four digits, a dash, two lower-case letters.
PATTERN='[A-Z][a-z]+-[0-9]{4}-[a-z]{2}'

if [ "$#" -eq 0 ]; then
  echo "usage: bash module_09/no_password_test.sh <file> [<file> ...]"
  exit 1
fi

found=0
for file in "$@"; do
  if [ ! -r "$file" ]; then
    # A file that cannot be read cannot be called clean. why: a pass has to mean "looked and
    # found nothing", not "did not look".
    echo "$file: cannot read it, so cannot say it is clean"
    found=1
    continue
  fi
  # -n gives line numbers, -a reads the file as text even if it looks binary, and cut keeps only
  # the number before the first colon, so the matching line itself is thrown away here.
  lines=$(LC_ALL=C grep -naE -- "$PATTERN" "$file" | cut -d: -f1)
  for line in $lines; do
    echo "$file: line $line matches the temporary-password pattern"
    found=1
  done
done

if [ "$found" -ne 0 ]; then
  exit 1
fi
echo "no matches"
exit 0
