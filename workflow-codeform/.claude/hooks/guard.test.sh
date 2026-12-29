#!/usr/bin/env bash
# Uso: .claude/hooks/guard.test.sh  (sai com 1 se algum caso falhar)
guard="$(dirname "$0")/guard.sh"
fail=0

check() { # $1: esperado (0 passa, 2 bloqueia); $2: comando
  jq -n --arg c "$2" '{tool_input:{command:$c}}' | "$guard" >/dev/null 2>&1
  local got=$?
  if [ "$got" = "$1" ]; then echo "ok    ($1) $2"; else echo "FALHA ($1 esperado, $got obtido) $2"; fail=1; fi
}

pass() { check 0 "$1"; }
deny() { check 2 "$1"; }

pass 'ls -la'
pass 'gsutil ls gs://bucket'
pass 'gcloud storage ls gs://bucket'
pass 'gsutil stat gs://bucket/obj'
deny 'gsutil rm gs://bucket/obj'
deny 'gsutil -m rsync -r a gs://bucket'
deny 'gcloud storage cp x gs://bucket/'
deny 'gcloud storage buckets update gs://bucket --lifecycle-file=x'
pass 'RECONCILE_ORPHANS_APPLY=false npm start'
deny 'RECONCILE_ORPHANS_APPLY=true npm start'
deny 'export RECONCILE_ORPHANS_APPLY=1'
pass 'git push origin feat/1-x'
pass 'git push -u origin feat/1-x'
deny 'git push --force'
deny 'git push -f origin feat/1-x'
deny 'git push --force-with-lease origin feat/1-x'
deny 'git push origin main'
deny 'git push origin HEAD:development'
pass 'git commit -m "fix push to main"'
pass 'git switch -c feat/922-x'
pass 'git switch -c claude/abc'
deny 'git switch -c feat/document-templates'
deny 'git checkout -b minha-branch origin/development'
pass 'git checkout -b fix/5-y origin/development'
deny 'gh issue develop 701 --name feat/document-templates'
pass 'gh issue develop 701 --name feat/701-modelos'
pass 'gh issue create --title "[LW] algo"'
pass "gh issue create -t '[LD] algo' --body x"
deny 'gh issue create --title "[DOC] algo"'
deny 'gh issue create --title "[LW] algo."'
deny 'gh issue create --title "algo sem prefixo"'
pass 'gh issue create --title "[PLT] algo"'
pass 'gh issue create --title "[BILL] algo"'
pass 'gh issue create --title "$TITLE"'

# valid_branch direto
. "$(dirname "$0")/../../.githooks/conventions.sh"
for b in feat/922-x claude/abc; do
  if valid_branch "$b"; then echo "ok    valid_branch $b"; else echo "FALHA valid_branch $b"; fail=1; fi
done
if valid_branch feat/document-templates; then echo "FALHA valid_branch feat/document-templates"; fail=1; else echo "ok    valid_branch feat/document-templates (inválida)"; fi

exit $fail
