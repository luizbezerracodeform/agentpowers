#!/usr/bin/env bash
# PreToolUse de Bash: bloqueia (exit 2) o que o CLAUDE.md proíbe ou o time padroniza.
. "${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel)}/.githooks/conventions.sh"

cmd=$(jq -r '.tool_input.command // empty')
lc=${cmd,,}
sp='[[:space:]]'

block() {
  echo "Bloqueado: $1" >&2
  exit 2
}

# Bucket GCS compartilhado por dev, homologação e produção (CLAUDE.md §0).
[[ $lc =~ gsutil[^\;\&\|]*$sp(rm|cp|mv|rsync|rb|mb|setmeta)($sp|$) ]] ||
  [[ $lc =~ gcloud$sp+storage[^\;\&\|]*$sp(rm|cp|mv|rsync|buckets$sp+(update|create|delete))($sp|$) ]] &&
  block "escrita no bucket GCS afeta produção (CLAUDE.md §0). Peça ao usuário."

[[ $lc =~ reconcile_orphans_apply=[\"\']?(true|1)([\"\'\;\&\|]|$sp|$) ]] &&
  block "RECONCILE_ORPHANS_APPLY nunca deve ser ligado: apagaria objetos de outros ambientes (CLAUDE.md §0)."

git_push=$(grep -oE "(^|[;&|(]|$sp)git($sp+(-C|-c)$sp+[^[:space:]]+|$sp+--[^[:space:]]+)*$sp+push([^;&|]*)" <<<"$cmd")
if [ -n "$git_push" ]; then
  [[ $git_push =~ $sp(--force|--force-with-lease|-[a-zA-Z]*f[a-zA-Z]*)([=[:space:]]|$) ]] &&
    block "git push com force não é permitido."
  [[ $git_push =~ ($sp|:|\+|refs/heads/)(main|development)($sp|$) ]] &&
    block "push direto para main/development não é permitido; abra um PR."
fi

# Nome com variável ($, crase) não dá para validar: passa.
while IFS= read -r name; do
  [ -z "$name" ] || [[ $name == *[\$\`]* ]] && continue
  name=${name//[\"\']/}
  name=${name#--name=}
  valid_branch "$name" || block "branch '$name' não segue <type>/<n>-<nome> (ex.: feat/922-nome-curto)."
done < <(
  {
    grep -oE "git[^;&|]*$sp(switch$sp+(-c|-C|--create)|checkout$sp+(-b|-B))$sp+[^[:space:];&|]+" <<<"$cmd" |
      sed -E "s/.*$sp(-c|-C|--create|-b|-B)$sp+//"
    grep -oE "gh$sp+issue$sp+develop[^;&|]*$sp(--name|-n)([=[:space:]])+[^[:space:];&|]+" <<<"$cmd" |
      sed -E "s/.*$sp(--name|-n)([=[:space:]])+//"
  }
)

if [[ $cmd =~ gh$sp+issue$sp+create ]]; then
  re="$sp(-t|--title)(=|$sp+)(\"([^\"]*)\"|'([^']*)')"
  if [[ $cmd =~ $re ]]; then
    title=${BASH_REMATCH[4]:-${BASH_REMATCH[5]}}
    [[ $title == *'$'* ]] ||
      valid_issue_title "$title" ||
      block "título de issue '$title' deve ser '[LW|LC|LD|PLT|BILL] descrição', até 72 caracteres, sem ponto final."
  fi
fi

exit 0
