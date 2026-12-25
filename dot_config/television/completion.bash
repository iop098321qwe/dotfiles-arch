# Use selection-only sources. Interactive channels may bind Enter to an action.
_tv_complete() {
  local left=${READLINE_LINE:0:READLINE_POINT} right=${READLINE_LINE:READLINE_POINT}
  local word=${left##*[[:space:]]} src selected quoted
  local before=${left%"$word"}
  case $before in
    'git switch '*|'git checkout '*|'git merge '*|'git rebase '*)
      src='git branch --format="%(refname:short)"' ;;
    'git add '*|'git restore '*)
      src='git ls-files -m -o --exclude-standard | sort -u' ;;
    'cd '*|'ls '*|'rmdir '*) src='fd -t d -H -E .git -E node_modules -E .cache' ;;
    'z '*) src='zoxide query -l' ;;
    'sesh connect '*) src='sesh list -d' ;;
    'chezmoi edit '*) src='chezmoi managed -i files -p absolute' ;;
    'man '*) src="apropos . | cut -d ' ' -f1 | sort -u" ;;
    'cbc '*) src="printf '%s\n' config doctor list pkg test update" ;;
    *) src='fd -t f -H -E .git -E node_modules -E .cache' ;;
  esac
  selected=$(tv --source-command "$src" --no-preview --no-remote --input "$word") || return 0
  [[ -n $selected && $selected != *$'\n'* ]] || return 0
  printf -v quoted '%q' "$selected"
  READLINE_LINE=$before$quoted$right
  READLINE_POINT=$((${#before} + ${#quoted}))
}
bind -m vi-insert -x '"\C-t":_tv_complete'
bind -m emacs-standard -x '"\C-t":_tv_complete'
