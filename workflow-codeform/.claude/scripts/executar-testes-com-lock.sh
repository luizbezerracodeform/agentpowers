#!/usr/bin/env bash
# Compatível com o lock por diretório da v2; compartilhado por worktrees Git.
set -euo pipefail
if (($# == 0)); then
  echo 'Uso: .claude/scripts/executar-testes-com-lock.sh <comando de teste> [argumentos...]' >&2
  exit 64
fi
common="$(git rev-parse --path-format=absolute --git-common-dir)"
lock="$common/sprint-lanes/test.lock"
mkdir -p "$(dirname "$lock")"
# Não rouba locks nem espera indefinidamente.
for ((attempt=0; attempt<60; attempt++)); do
  if mkdir "$lock" 2>/dev/null; then
    trap 'rmdir "$lock"' EXIT
    "$@"
    exit $?
  fi
  sleep 5
done
echo 'Lock de testes ocupado há 5 minutos. Verifique a execução antes de solicitar autorização para remover o lock.' >&2
exit 75
