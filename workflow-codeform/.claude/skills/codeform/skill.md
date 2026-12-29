---
name: codeform
description: Metodologia pessoal de specs em 5 comandos (brainstorm → plan → execute | orchestrate → release). Use quando o usuário quiser estudar uma feature/iniciativa e desenhar o wireframe (brainstorm), escrever PROJECT_CONTEXT + sprints e validá-los num dry-run independente (plan), implementar uma sprint com review e auditoria de segurança por agentes filhos (execute), paralelizar sprints independentes em lanes no Orca (orchestrate), ou validar a branch com ci:check e abrir o PR (release). Roteia para /codeform:brainstorm, /codeform:plan, /codeform:execute, /codeform:orchestrate e /codeform:release e aplica as regras MANDATORY (sem tipagem fraca, lint corrigido na fonte, sem legado, Object Calisthenics, YAGNI/KISS/DRY, SDD/TDD, comentários só como exceção justificada). /issue é independente do ciclo e serve também ao fluxo sprint: só cria issues.
---

# Specs Pessoais — Metodologia de Planejamento e Execução Baseada em Sprints (fluxo v2)

Esta skill faz o Claude Code **saber sozinho** qual comando do fluxo usar quando o usuário fala em estudar uma
feature, montar o `PROJECT_CONTEXT.md`, escrever e validar sprints, implementá-las, paralelizá-las ou abrir o PR.
A fonte de verdade detalhada está em `skills/codeform/methodology.md`; as instruções dos agentes filhos estão
em `skills/codeform/playbooks/` (como os filhos rodam: metodologia §0.10).

A unidade de trabalho é a **sprint** (histórias + critérios de aceite + task breakdown + Definition of Done),
no formato de `templates/sprint.template.md`.

## O ciclo → qual comando usar

| O usuário quer… | Use | Dentro dele (gates humanos entre as seções) |
|---|---|---|
| Entender a codebase/issue e, se houver tela, desenhar o wireframe | **`/codeform:brainstorm <objetivo \| issue>`** | estudo → **aprovar** → criar a branch → wireframe (agente filho, só se tocar frontend) → **aprovar** |
| Escrever `PROJECT_CONTEXT` + sprints + overview e validá-los | **`/codeform:plan`** | escrever (com plano de paralelização, flags e tier) → **aprovar** → dry-run (agente filho limpo) → **resolver gaps** |
| Implementar UMA sprint (em série, ou como lane com `--lane`) | **`/codeform:execute <sprint>`** | implementar → disparar o revisor (e segurança, conforme a flag) → corrigir o simples, escalar o sensível |
| Documentar o que uma sprint entregou (documento da feature, página de conceito, motion opcional) | **`/documentation <sprint>`** | chamado pelo `/codeform:execute` depois do Registro dos gates; um motion só é criado com o sim do usuário |
| Paralelizar sprints independentes (só no Orca) | **`/codeform:orchestrate`** (`--status`, `--merge`) | gate do plano (com conta, modelo e effort por lane) → N workers do Orca rodando `execute --lane` → fila de decisões → merge |
| Validar a branch e abrir o PR | **`/codeform:release [--base <branch>]`** | convenções do projeto + issues sincronizadas (pai) → `ci:check`: build/lint e suíte completa de testes por unidade (agentes filhos) → PR se tudo ✅ |
| Criar uma issue a partir de um problema | **`/issue`** | independente do ciclo (serve também ao fluxo `/sprint:*`); barra a criação se já houver issue do mesmo problema |

**Rota depois do `plan`:** o veredito do plano de paralelização (PROJECT_CONTEXT §11.1) decide. `serial` →
`/codeform:execute` sprint a sprint. `parcial`/`total` → `/codeform:orchestrate` para os blocos paralelos. Sem duas
ou mais sprints independentes num bloco, o orquestrador **não orquestra**: ele manda rodar o `execute`. Fora do
Orca, os blocos paralelos também vão sprint a sprint pelo `execute`.

**Respeite os gates humanos:** cada seção termina com uma revisão do usuário; não pule para a próxima sem
aprovação explícita. Se o usuário descrever a tarefa sem nomear o comando, identifique em que ponto do ciclo
ele está e ofereça/rode o comando correspondente.

## Onde cada regra vive

Esta skill só **roteia**; não repete regras. Tudo está em `methodology.md`:

| Tema | Seção |
|---|---|
| Contrato de Pair Programming, delegação (pai × agentes filhos: workers do Orca, subagentes Claude fora do Orca; lanes são sessões), relatório e explicação só em versão simples + desenho + TL;DR | §0 (§0.7–§0.10) |
| Idioma de saída (pt-BR nas respostas e nos artefatos) | cabeçalho do `methodology.md` |
| Paths canônicos, artefatos, sub-issues e sincronia com a issue | §2 |
| Regras MANDATORY | §3 |
| Object Calisthenics, YAGNI/KISS/DRY, comentários | §4 |
| SDD/TDD, tipos de teste, execução de testes escopada e sequencial | §5 |
| Plano de paralelização, tiers (complexidade), lanes no Orca; escolha de modelo/effort | §6, §0.10 |
| Achados simples × sensíveis e o loop de correção | §7 |
| Decisões que a issue não deixa explícitas (buscar → seguir com a fonte, ou perguntar → linha na tabela de decisões do `PROJECT_CONTEXT.md` e na sprint) e a contagem de paradas | §0.11, §2 |
| Comentário de validações em cada sub-issue e na issue pai no release | §2 ("Entregue, prove") |
| Lista de impacto antes de escrever código | §5.1 |

Formatos dos artefatos: `templates/sprint.template.md`, `templates/project-context.template.md`
e `templates/sprints-overview.template.md`. Esta skill cobre o **ciclo**, não redefine esses formatos.
