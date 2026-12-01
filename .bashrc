gopush() {
  [ ! -d .git ] && git init -q -b main
  if [ ! -f README.md ]; then
    {
      echo "# $(basename "$PWD")"
      echo ""
      echo "## Files"
      for f in *; do
        [ -f "$f" ] && [ "$f" != "README.md" ] && echo "- \`$f\`"
      done
    } > README.md
  fi
  git add -A
  git commit -q -m "${1:-Update}" 2>/dev/null
  if git config remote.origin.url >/dev/null; then
    git push -q -u origin main && echo "Pushed to GitHub!"
  else
    gh repo create --public --source=. --remote=origin --push
  fi
}
