#!/usr/bin/env bash
set -euo pipefail
wrapper="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/executar-testes-com-lock.sh"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git init -q "$tmp"
cd "$tmp"
# Confere se o lock fica ativo durante a execução e é liberado após sucesso ou falha.
lock="$(git rev-parse --path-format=absolute --git-common-dir)/sprint-lanes/test.lock"
"$wrapper" bash -c 'test -d "$1"' _ "$lock"
test ! -e "$lock"
rc=0
"$wrapper" bash -c 'exit 42' || rc=$?
test "$rc" -eq 42
test ! -e "$lock"
rc=0
"$wrapper" || rc=$?
test "$rc" -eq 64
echo 'OK: lock ativo durante execução, liberação em sucesso/falha e código de saída preservado.'
