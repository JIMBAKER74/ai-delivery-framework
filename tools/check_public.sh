#!/usr/bin/env bash
# Run before every commit and every push of anything that will be public.
#
#   bash tools/check_public.sh [path to your private patterns file]
#
# Run it from inside the repository you are about to publish. From a project that keeps the
# framework beside it:  bash ../ai-delivery-framework/tools/check_public.sh
#
# Two kinds of check:
#   STOP     things that must never be published: e-mail addresses, IP addresses, prices,
#            key material, server access, paths on your machine, package ids, commit hashes
#            from private repositories, and every string in your private patterns file.
#            The private strings are also searched for in every commit's message and in
#            the address each commit is by, because a push publishes those too.
#            Any hit exits 1. Nothing is committed until it's clean.
#   GUARDED and remind
#            topics you want a person to read before publishing. Printed; they never block.
#            Among them: the names and addresses on commits that no remote has yet.
#
# The exact private strings (names, addresses, account, key and repository names, an
# employer's name) live outside the public folder, one per line, in a file you keep private:
# ../private_patterns.txt by default, or the path in PRIVATE_PATTERNS, or the first argument.
# So this script can be published without them.
#
# The scan finds strings. It can't find a sentence that says more than you meant to say:
# read every file before it is committed.
set -uo pipefail
# The repository checked is the one you run this from, not the one this file sits in: a project
# that runs the framework's copy checks itself.
PATTERNS="${1:-${PRIVATE_PATTERNS:-../private_patterns.txt}}"
case "$PATTERNS" in /*) ;; *) [ -f "$PATTERNS" ] && PATTERNS="$(cd "$(dirname "$PATTERNS")" && pwd)/$(basename "$PATTERNS")" ;; esac
TOP=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "check_public: not inside a git repository. Run it from the folder you are about to publish." >&2; exit 2; }
cd "$TOP"
[ -f "$PATTERNS" ] || { [ -f "$TOP/${1:-${PRIVATE_PATTERNS:-../private_patterns.txt}}" ] && PATTERNS="$TOP/${1:-${PRIVATE_PATTERNS:-../private_patterns.txt}}"; }

# This file holds the patterns it searches for, so it is left out wherever it sits.
FILES=$(git ls-files --cached --others --exclude-standard 2>/dev/null | grep -Ev '(^|/)check_public\.sh$' | sort)
[ -z "$FILES" ] && { echo "No files to check."; exit 0; }

stops=0
stop() { # label, extended regex
  local out
  out=$(grep -nEHi -- "$2" $FILES 2>/dev/null) || return 0
  printf '\n[STOP: %s]\n%s\n' "$1" "$out"; stops=$((stops + 1))
}
note() { # tag, label, extended regex
  local out
  out=$(grep -nEHi -- "$3" $FILES 2>/dev/null) || return 0
  printf '\n[%s: %s]\n%s\n' "$1" "$2" "$out"
}

stop "e-mail address"   '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
stop "IPv4 address"     '\b([0-9]{1,3}\.){3}[0-9]{1,3}\b'
stop "price string"     '(\$|USD ?|£|€) ?[0-9]+([.,][0-9]{2})?'
stop "key material"     'BEGIN [A-Z ]*KEY|AuthKey_|\.p8\b|\.pem\b|\.jks\b|key\.properties|issuer\.txt|keystore'
stop "server access"    'cPanel|\bssh |/home/[a-z]|public_html'
stop "path on the author's machine" '/Users/|~/\.[a-z]+/|C:\\\\'
stop "package id"       '\bcom\.[a-z0-9]+\.[a-z0-9.]+'

# The team feedback folder is private. It is safe only while git ignores it and tracks none of it.
if [ -n "$(git ls-files team_feedback 2>/dev/null)" ] || { [ -d team_feedback ] && ! git check-ignore -q team_feedback/x 2>/dev/null; }; then
  printf '\n[STOP: team_feedback/ is tracked, or not ignored]\nList team_feedback/ in .gitignore, and remove what is tracked with: git rm -r --cached team_feedback\n'; stops=$((stops + 1))
fi

# Commit hashes: 7 to 40 hex characters with at least one digit and one letter a-f.
# Public hashes (none yet) can be listed in ALLOW_HASHES, separated by spaces.
ALLOW_HASHES=""
hashes=$(grep -noEH -- '\b[0-9a-f]{7,40}\b' $FILES 2>/dev/null | awk -F: '$3 ~ /[0-9]/ && $3 ~ /[a-f]/' )
for a in $ALLOW_HASHES; do hashes=$(printf '%s\n' "$hashes" | grep -v -- "$a"); done
if [ -n "$hashes" ]; then printf '\n[STOP: commit hash or hex id]\n%s\n' "$hashes"; stops=$((stops + 1)); fi

if [ -f "$PATTERNS" ]; then
  while IFS= read -r p; do
    { [ -z "$p" ] || [ "${p#\#}" != "$p" ]; } && continue
    out=$(grep -nFHi -- "$p" $FILES 2>/dev/null) && { printf '\n[STOP: private string]\n%s\n' "$out"; stops=$((stops + 1)); }
  done < "$PATTERNS"
else
  echo "warning: $PATTERNS not found; the exact-string checks were skipped" >&2
fi

# A push publishes more than the files: what each commit's message says, and the address it is by.
# Every commit reachable from here is searched for the private strings, in its message and in its
# author's and committer's addresses. An address the code host gives for this purpose ("noreply")
# is left out, and so are the names: an author's name is public by choice. The names and addresses
# on commits that no remote has yet are printed, since those are the ones about to be published.
if git rev-parse -q --verify HEAD >/dev/null 2>&1; then
  if [ -f "$PATTERNS" ]; then
    said=$(git log --format='message of %ad: %s %b' --date=short HEAD 2>/dev/null)
    by=$(git log --format='%ae%n%ce' HEAD 2>/dev/null | sort -u | grep -vi 'noreply')
    while IFS= read -r p; do
      { [ -z "$p" ] || [ "${p#\#}" != "$p" ]; } && continue
      out=$(printf '%s\n' "$said" | grep -Fi -- "$p") \
        && { printf '\n[STOP: private string in a commit message]\n%s\n' "$(printf '%s\n' "$out" | head -5)"; stops=$((stops + 1)); }
      out=$(printf '%s\n' "$by" | grep -Fi -- "$p") \
        && { printf '\n[STOP: private string in the address a commit is by]\n%s\n' "$out"; stops=$((stops + 1)); }
    done < "$PATTERNS"
  fi
  who=$(git log --format='%an <%ae>%n%cn <%ce>' HEAD --not --remotes 2>/dev/null | sort -u)
  [ -n "$who" ] && printf '\n[remind: a push publishes these names and addresses with the commits no remote has yet]\n%s\n' "$who"
fi

# Add your own topics to read before publishing. They print; they never block. For example:
# note GUARDED "sales figures: no numbers" 'revenue|downloads|pricing'
note remind "an estimate or multiplier: say whose estimate it is" \
  '[0-9]+ ?(x|×) faster|times faster|hours saved|team of [0-9]+|twice the time|twice as long'

if [ "$stops" -eq 0 ]; then echo; echo "check_public: nothing to stop ($(echo "$FILES" | wc -l | tr -d ' ') files). Read any GUARDED and remind lines above."; exit 0; fi
printf '\ncheck_public: %d kinds of private material found. Do not commit until this is clean.\n' "$stops"; exit 1
