# Iniciativas

<small class="doc-updated">Última atualização: 2026-12-17</small>

Uma iniciativa é a pasta de plano de um trabalho grande. O número da issue liga a iniciativa à branch ([branchs.md](./branchs.md)) e à issue ([issues.md](./issues.md)).

| Item | Padrão | Exemplo (issue #722) |
|---|---|---|
| Pasta da iniciativa | `docs/sprints/<produto>/<n>-<nome-curto>/` | `docs/sprints/lumia-chat/722-model-cost-awareness/` |

## Regras

- Só existe quando o trabalho é grande o bastante para ter plano. Fica em `docs/sprints/<produto>/<n>-<nome-curto>/`, direto na pasta do produto, sem subpasta por serviço ou módulo.
- `<n>` e `<nome-curto>` são os mesmos da branch.
- Produto, pelo prefixo da issue: `[LW]` → `lumia-work/`, `[LC]` → `lumia-chat/`, `[LD]` → `lumia-docs/`, `[PLT]` → `platform/`, `[BILL]` → `billing/`. Observabilidade tem `observability/`.
- Pasta em minúsculas, kebab-case, sem acento nem espaço. Pastas antigas (Title-Kebab) não são renomeadas.
- Arquivos dentro da iniciativa: MAIÚSCULAS e snake_case (`PROJECT_CONTEXT.md`, `SPRINT_NN_*.md`, `ADR_NN_*.md`, `ESTUDO_NN_*.md`).
- Iniciativas antigas vão para `docs/sprints/_legacy/<produto>/`, com `git mv` e aprovação do dono da área.
- Detalhe: [docs/README.md](../../README.md#padrão-de-nomes).
