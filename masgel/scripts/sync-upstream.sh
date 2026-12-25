#!/usr/bin/env bash
set -euo pipefail
# Run inside the MasGel fork; do not merge directly into main.
TAG=${1:?Usage: sync-upstream.sh v14.3.0}
[[ "$TAG" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]] || exit 2
[[ -z $(git status --porcelain) ]] || { echo 'Working tree must be clean'; exit 1; }
git remote get-url upstream
git fetch upstream "refs/tags/$TAG:refs/tags/upstream/$TAG"
git switch -c "sync/$TAG"
git merge --no-commit --no-ff "refs/tags/upstream/$TAG" || { echo 'Resolve conflicts manually; no automatic push.'; exit 1; }
echo 'Review changes, branding, legal notices, and tests. Commit only after verification.'
