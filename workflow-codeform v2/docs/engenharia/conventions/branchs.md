# Conventional Branch

<small class="doc-updated">Última atualização: 2026-12-21</small>

Este guia explica o padrão de nome de branch do monorepo Lumia. O número da issue liga a branch à issue e à pasta da iniciativa ([iniciativas.md](./iniciativas.md)). Os commits da branch seguem [commits.md](./commits.md).

---

## Formato

```
<tipo>/<n>-<nome-curto>
```

`<n>` é o número da issue de origem, sem zero à esquerda (issue #722: `feat/722-model-cost-awareness`). O número liga issue, branch e pasta da iniciativa (`docs/sprints/<produto>/<n>-<nome-curto>/`).

O nome da branch **não é validado em CI** ([`.github/workflows/conventions.yml`](../../../.github/workflows/conventions.yml)
valida apenas o título do PR e a regra "1 serviço por commit"). O padrão abaixo é convenção de equipe,
cobrada em revisão.

## Regras

- A branch sai de `development`. Correção urgente é a exceção: sai de `main` e volta por PR para `main`, seguida de merge-back em `development`. O nome continua `fix/<n>-<nome-curto>`.
- `<tipo>` é um de: `feat`, `fix`, `docs`, `test`, `refactor`, `perf`, `build`, `ci`, `chore`, `revert` (a lista de [types oficiais](./commits.md#types-oficiais), sem `style`). Não existem `feature/`, `bugfix/` nem `hotfix/`.
- Tudo em **lowercase**.
- Usar **kebab-case** (hífens, sem underscores nem espaços).
- Sem acentos, cedilha, ou caracteres especiais.
- **Não há segmento de scope**: a atribuição por serviço vive nos *commits*, que é o que o
  `release-please` lê (pelo caminho dos arquivos).
- O `<nome-curto>` deve ser curto (2–5 palavras, até 50 caracteres) e descritivo, sem ponto.
- **Sem issue, sem número.** Trabalho sem issue é exceção: crie a issue antes (`/issue`) e use o número dela.
- Não leva o nome do autor. Branch efêmera é apagada depois do merge.

## Exemplos corretos

```
feat/722-model-cost-awareness
fix/801-login-policy
ci/749-setup-uv
docs/767-reorganizar-documentacao
chore/760-dev-cli-runtime
refactor/790-auth-context
perf/812-query-optimization
test/820-workspace-unit-tests
build/830-upgrade-react-19
revert/835-remove-oauth-provider
```

## Exemplos incorretos e por quê

| Branch (errada)                        | Problema                                             |
| -------------------------------------- | ---------------------------------------------------- |
| `feature/billing`                      | `feature` não é um type oficial, use `feat`          |
| `fix/login_policy`                     | underscore não é permitido, use hífen                |
| `fix/Corrige Login Usuário`            | maiúsculas, espaços e acento não são permitidos      |
| `hotfix/crash`                         | `hotfix` não é um type oficial, use `fix`            |
| `feat/lumia-backend/billing-events`    | scope no meio — o scope é do commit, não da branch   |
| `billing-events`                       | falta o type — o formato requer `<tipo>/<n>-<nome>`  |
| `feat/billing-events`                  | falta o número da issue                              |
