set -euo pipefail

dir=$(mktemp -d)
cd "$dir"
git init --quiet --initial-branch "$BRANCH"
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git config credential.helper '!f() { echo username=x-access-token; echo "password=$TOKEN"; }; f'
git remote add origin "$REMOTE"
if [ -n "$(git ls-remote --heads origin "$BRANCH")" ]; then
  git fetch --quiet --depth 1 origin "$BRANCH"
  git reset --quiet --hard FETCH_HEAD
fi

jq -n --arg label "$LABEL" --arg message "$MESSAGE" --arg color "$COLOR" \
  '{schemaVersion: 1, label: $label, message: $message, color: $color}' > "$NAME.json"
git add "$NAME.json"
if git diff --cached --quiet; then
  echo "The badge has not changed"
  exit
fi
git commit --quiet --message "chore: update the $NAME badge"
git push --quiet origin "$BRANCH"
