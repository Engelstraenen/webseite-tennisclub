#!/bin/zsh
# gh-pages als ein Commit aus main:site bauen (nie subtree split)
set -e
cd "${0:A:h}/.."
C=$(git commit-tree $(git rev-parse main:site) -m pages)
[ ${#C} -eq 40 ] || { echo "commit-tree fehlgeschlagen"; exit 1; }
git -c http.postBuffer=524288000 push -f origin "${C}:refs/heads/gh-pages"
