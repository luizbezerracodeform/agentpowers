#!/usr/bin/env bash
# Funções compartilhadas pelos hooks. Espelha .github/workflows/conventions.yml:
# mantenha SERVICE_PATHS em sincronia com `servicePaths` de lá.
# Instalação, uma vez por clone: git config core.hooksPath .githooks

SERVICE_PATHS="
apps/lumia-frontend=lumia-frontend
apps/lumia-auth=lumia-auth
apps/lumia-landing-page=lumia-landing-page
services/lumia-backend=lumia-backend
services/lumia-document-processing=lumia-document-processing
services/pagamentos-backend=pagamentos-backend
services/iam-control-plane=iam-control-plane
services/lumia-agents=lumia-agents
runtimes/lumia-sandbox-manager-go=lumia-sandbox-manager
runtimes/lumia-tool-runner-go=lumia-tool-runner
runtimes/lumia-sandbox-exec=lumia-sandbox-exec
infra/litellm=litellm
"

COMMIT_TYPES='feat|fix|docs|test|refactor|perf|build|ci|chore|revert'

# stdin: um arquivo por linha. stdout: serviços tocados, sem repetição.
# Arquivos que não geram changelog não contam (igual ao CI).
services_of() {
  local file prefix service
  while IFS= read -r file; do
    case ${file##*/} in CHANGELOG.md | VERSION | .gitignore | .env | .env.*) continue ;; esac
    while IFS== read -r prefix service; do
      [ -z "$prefix" ] && continue
      case $file in "$prefix" | "$prefix"/*)
        echo "$service"
        break
        ;;
      esac
    done <<<"$SERVICE_PATHS"
  done | sort -u
}

# $1: saída de services_of. Sucesso se há mais de um serviço.
has_many() {
  [ -n "$(printf '%s\n' "$1" | sed -n '2p')" ]
}

# $1: assunto do commit. Gerados pelo git (merge, revert, fixup, squash) passam.
valid_subject() {
  local conventional="^($COMMIT_TYPES)(\([^)]+\))?!?: .+"
  [[ $1 =~ $conventional ]] || [[ $1 =~ ^(Merge\ |Revert\ \"|fixup!\ |squash!\ ) ]]
}

# $1: nome da branch: <type>/<n>-<nome>, nome até 50 caracteres. Branches de integração e de ferramenta passam.
valid_branch() {
  local pattern="^($COMMIT_TYPES)/[0-9]+-[a-z0-9-]{1,50}$"
  [[ $1 =~ $pattern ]] || [[ $1 =~ ^(main|development|claude/|worktree-) ]]
}

# $1: título da issue: [PREFIXO] descrição, até 72 caracteres, sem ponto final. Prefixo = produto: LW Lumia Work,
# LC Lumia Chat, LD Lumia Docs, PLT Plataforma (o que cruza os produtos), BILL cobrança. Tabela em docs/README.md.
valid_issue_title() {
  [[ $1 =~ ^\[(LW|LC|LD|PLT|BILL)\]\ .+[^.]$ ]] && [ "${#1}" -le 72 ]
}

# $1: sha. Imprime um problema por linha; nada se o commit está de acordo.
check_commit() {
  local sha=$1 subject services
  subject=$(git log -1 --format=%s "$sha")
  if ! valid_subject "$subject"; then
    echo "  ${sha:0:9} mensagem fora do padrão type(scope): descrição: $subject"
  fi
  services=$(git diff-tree --root --no-commit-id --name-only -r "$sha" | services_of)
  if has_many "$services"; then
    echo "  ${sha:0:9} [$(printf '%s' "$services" | tr '\n' ',')] $subject"
  fi
}

# $1: nome do serviço. Imprime o caminho dele no monorepo.
service_path_of() {
  local prefix service
  while IFS== read -r prefix service; do
    [ "$service" = "$1" ] && echo "$prefix" && return 0
  done <<<"$SERVICE_PATHS"
}

# $1: caminho do serviço. Roda o `check:static` dele, o mesmo script que o `extra_check_command` do CI chama; o serviço
# sem o script não tem checagem estática além de lint e testes. Imprime o problema; nada se passou.
check_static() {
  local path=$1
  grep -q '"check:static"' "$path/package.json" 2>/dev/null || return 0
  if [ ! -d "$path/node_modules" ]; then
    echo "  $path: sem node_modules; rode npm ci nele para o pre-push conferir o que o CI confere."
    return 0
  fi
  if [ -n "$(git status --porcelain -- "$path")" ]; then
    echo "Aviso: $path tem mudanças não commitadas; o check:static confere a árvore de trabalho." >&2
  fi
  if ! npm --prefix "$path" run --silent check:static >&2; then
    echo "  $path: npm run check:static reprovou (a saída está acima)."
  fi
}
