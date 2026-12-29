# workflow-codeform

O fluxo `/codeform:*`, copiado do `lumia-monorepo` (`origin/development`, commit `dd035ce416`).
Os caminhos são os mesmos do repositório de origem.

```
/codeform:brainstorm → /codeform:plan → /codeform:execute (ou /codeform:orchestrate) → /codeform:release
```

`/issue` e `/documentation` são chamados à parte ou de dentro do ciclo.

## O que tem aqui

| Caminho | Conteúdo |
|---|---|
| `.claude/commands/` | os 5 comandos `codeform`, `issue` e `documentation` |
| `.claude/skills/` | `codeform` (metodologia, playbooks, templates) e `documentation` (inclui os motions) |
| `.claude/agents/` | os 7 agentes filhos |
| `.claude/hooks/`, `.claude/settings.json` | o guard de comandos Bash e o teste dele |
| `.claude/codeform-CLAUDE.md`, `CLAUDE.md`, `CONTRIBUTING.md` | instruções e convenções |
| `.githooks/` | `commit-msg`, `pre-commit`, `pre-push` |
| `.github/` | templates de issue e PR, workflow de convenções, config do release-please |
| `docs/` | convenções, templates e os padrões que os agentes leem |

## Como usar em outro projeto

1. Copie o conteúdo desta pasta para a raiz do projeto, sem sobrescrever arquivos que já existem sem antes comparar.
2. Ative os hooks: `git config core.hooksPath .githooks`.
3. Confira o guard: `bash .claude/hooks/guard.test.sh`.

## O que é específico do Lumia e precisa ser adaptado

- `CLAUDE.md`: bucket GCS, lista de serviços, fronteiras entre módulos, ids do board do GitHub.
- Lista de serviços em `.githooks/conventions.sh`, `.github/workflows/conventions.yml` e `.github/release-please-config.json`.
- Prefixos de issue (`LW`, `LC`, `LD`, `PLT`, `BILL`) em `.githooks/conventions.sh`.
- `.claude/agents/`: caminhos `apps/lumia-frontend` e `services/lumia-backend`.

## O que ficou de fora

- O fluxo antigo `/sprint:*` e a skill `workflow-sprints`, que o codeform substitui.
- Skills fora do ciclo: `arch-maps`, `lesson`, `quiz`, `spaced-repetition`, `video-lesson`.
- Documentação do produto (`docs/design-system`, `docs/features`, `docs/sprints`, `docs/conceitos`) e os workflows de CI
  e deploy. Alguns links internos apontam para esses arquivos e não abrem aqui. O `frontend-specialist` exige
  `docs/design-system`.
