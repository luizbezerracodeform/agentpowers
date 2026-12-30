# Fluxo de trabalho com skills e commands

<small class="doc-updated">Última atualização: 2026-12-21</small>

Como uma demanda vira código usando o Claude Code. Este documento diz **qual comando usar em cada etapa**; o
fluxo de issue, branch, commit e PR está no [manual de projeto](../pm-po-patterns/codeform-manual-scrum.md), e
o SDD e o TDD, em [`sdd-e-tdd.md`](sdd-e-tdd.md).

Os commands ficam em `.claude/commands/` e as skills em `.claude/skills/`. Existem **dois fluxos**. Os dois seguem
a mesma ideia: o humano aprova cada etapa antes da próxima.

![Animação em cinco cenas: a página tem três partes; no fluxo codeform, cada comando, issue, brainstorm, plan, execute, orchestrate e release, com o que faz e o portão humano dele; no fluxo sprint, cada fase, de issue a ci-check, com o equivalente no codeform, e com review e security rodando à parte; a skill documentation é chamada pelo execute dos dois fluxos e, no sprint, de novo por review e security com --update; ela escreve o documento da feature, a página de conceito se houver conceito novo e o motion só com a confirmação do usuário, e sem o documento o PR é bloqueado; dois fluxos, uma skill, e quem aprova é o usuário.](fluxo-de-trabalho-animacao.svg)

A animação usa a iniciativa da issue #767 como exemplo: 9 sprints, em que a S06, de tier `critical`, para e espera a decisão do
usuário porque escreve no GitHub (`SPRINTS_OVERVIEW.md` da iniciativa).

## Fluxo `codeform` (5 comandos)

Fonte de verdade: [`methodology.md`](../../../../.claude/skills/codeform/methodology.md), §1.

```plaintext
brainstorm  →  plan  →  execute (ou orchestrate)  →  release
```

| Comando | O que faz | Portão humano |
|---|---|---|
| `/issue` | Cria a issue a partir do problema, com estudo breve e preenchimento do board; barra a criação se já houver issue do mesmo problema. Serve aos dois fluxos. | confirmar título e valores do board |
| `/codeform:brainstorm` | Estuda o código (só leitura), cria a branch e, se mexe em frontend, desenha o wireframe. | aprovar o entendimento; aprovar o desenho |
| `/codeform:plan` | Escreve `PROJECT_CONTEXT.md`, `SPRINTS_OVERVIEW.md` e as `SPRINT_NN_*.md`; depois faz o dry-run num agente limpo. | aprovar os artefatos; resolver os gaps |
| `/codeform:execute <sprint>` | Implementa **uma** sprint e, ao terminar, chama o revisor (e a segurança, se o risco pedir). | achados sensíveis ou críticos vão para o humano |
| `/codeform:orchestrate` | Só no Orca. Roda 2 ou mais sprints independentes em paralelo, cada uma num worker. | aprovar o plano de despacho |
| `/codeform:release` | Valida convenções, roda o `ci:check` (suíte completa) e abre o PR se tudo passar. | qualquer falha ou aviso para e reporta |

Pontos que mudam o uso:

- **Review** é obrigatório quando a sprint toca lógica de negócio, API pública, fluxo crítico ou frontend.
- **Security** é obrigatório quando toca entrada externa, autenticação, persistência, dado sensível ou LLM.
  Quem decide é o agente do `execute`, pelo diff real.
- **Achado simples:** o agente corrige. **Achado sensível ou crítico:** vai para o humano (§7).
- **Paralelismo:** o `plan` registra o plano de paralelização e o *tier* de cada sprint (`light`, `standard`,
  `heavy`, `critical`). Sem 2 sprints independentes, o `orchestrate` não orquestra e manda usar o `execute`.
- **Suíte completa** de testes: só no `release`. Antes dele, só testes do que mudou, um de cada vez.

## Fluxo `sprint` (a issue e 8 portões)

Fonte de verdade: [`methodology.md`](../../../../.claude/skills/workflow-sprints/methodology.md). Faz o mesmo
caminho com um comando por fase. A issue vem antes; os 8 portões vão do `study` ao `ci-check`, e cada um termina
em revisão humana.

```plaintext
issue → study → wireframe → write → dry-run → execute → review → security → ci-check
```

| Comando | Fase |
|---|---|
| `/issue` | abre a issue no board (comum aos dois fluxos) |
| `/sprint:study` | estuda o código, sem criar nada |
| `/sprint:wireframe` | wireframe de alta fidelidade (só se toca frontend) |
| `/sprint:write` | escreve `PROJECT_CONTEXT.md` e as sprints |
| `/sprint:dry-run` | simula as sprints e acha gaps; obrigatório antes do primeiro `execute` |
| `/sprint:execute` | implementa uma sprint |
| `/sprint:review` | revisão de código pós-execução |
| `/sprint:security` | auditoria de segurança pós-review |
| `/sprint:ci-check` | valida a branch antes do PR |

## Como um fluxo corresponde ao outro

| `sprint` | `codeform` |
|---|---|
| `issue` | `issue` |
| `study` + `wireframe` | `brainstorm` |
| `write` + `dry-run` | `plan` |
| `execute` + `review` + `security` | `execute` |
| (não existe) | `orchestrate` |
| `ci-check` | `release` |

A diferença é **quem executa** cada parte, não quem decide: no `codeform`, o `execute` chama o revisor sozinho; no
`sprint`, você roda `review` e `security` como comandos à parte.

## A issue acompanha o desenvolvimento

Nos dois fluxos, com issue de origem, o Claude mantém a issue pai e as sub-issues em dia. Cada História vira uma
sub-issue, só para acompanhamento: os arquivos da pasta da iniciativa continuam a fonte da verdade.

| Quando | O que acontece na issue |
|---|---|
| A pasta da iniciativa é criada | o caminho dela é comentado na issue |
| O plano é aprovado (`plan`; `dry-run` no `sprint`) | uma sub-issue por História |
| Uma decisão aprovada muda algo | o corpo da pai e das sub-issues afetadas é atualizado na hora |
| A sprint é implementada (`execute`) | o checklist da sub-issue é marcado e as validações são comentadas (no `codeform`, junto com o fechamento da linha seguinte) |
| A qualidade e a segurança são aprovadas (`execute` no `codeform`; `review` ou `security` no `sprint`) | a História é fechada e a pai é atualizada |
| A branch está pronta (`release`; `ci-check` no `sprint`) | confere que tudo está fechado e comenta as validações na pai |

Quem tem critério pendente ou sub-issue aberta não passa dessa última etapa: a issue pendente bloqueia o PR.

## A documentação é escrita pela skill `documentation`

Nos dois fluxos, toda sprint que cria ou altera uma feature entrega também o documento dela em
`docs/features/<produto>/<conceito>/README.md`. Quem escreve é a **skill `documentation`** (`.claude/skills/documentation/`, comando
`/documentation`), chamada pelos dois fluxos para o `execute` não repetir a regra. Ela só afirma o que leu no código final. A
regra de quando o documento é obrigatório está em `methodology.md` §5.1.1 de cada fluxo.

| Quando | O que acontece |
|---|---|
| A sprint é escrita (`plan`; `write` no `sprint`) | a sprint de feature ganha uma task `[Docs]` com o caminho do documento; a sprint só de docs, `ci`, `chore` ou infra declara "nenhum" com o motivo; toda sprint declara a linha `Motion` (o padrão é "nenhum") |
| O plano é validado (dry-run) | sprint de feature sem a task, sem a declaração ou sem a linha `Motion` é uma lacuna |
| A sprint é implementada e revisada (`execute`) | o `execute` chama a skill: ela cria ou atualiza o documento da feature, escreve uma página em `docs/conceitos/` se houver conceito novo e decide o motion |
| Uma correção aprovada muda o que o documento descreve (`review` ou `security` no `sprint`) | a skill é chamada de novo, só para ajustar o que mudou |
| A branch está pronta (`release`; `ci-check` no `sprint`) | documento ausente, ou um motion declarado que não existe, bloqueia o PR |

Além de ser chamada pelo `execute`, a skill roda sozinha:

| Comando | Quando usar |
|---|---|
| `/documentation <sprint>` | documentar uma sprint ou uma feature antiga |
| `/documentation <sprint> --update` | uma correção aprovada mudou o que o documento descreve: ajusta só isso |
| `/documentation <página> --motion` | criar só o motion de uma página que já existe, sem sprint |

### Nem toda documentação precisa de motion

Um motion é uma animação curta (um SVG escuro, mostrado na própria página) que explica um **processo**. A skill só o propõe
quando todos os critérios valem: o assunto é um processo ou uma mudança de estado ao longo do tempo; texto e tabela explicam
mal; é um conceito que o time lê mais de uma vez; há dado e exemplo reais; e o comportamento é estável. A abertura e o
fechamento de cada motion desenham o assunto dele (o ciclo do TDD, as três partes da página de fluxo), em vez de repetir a arte de outro. Conteúdo de
referência, cadastros simples, correção de bug e mudança pequena ficam sem motion. **Quem decide é o usuário**: a skill
pergunta, diz o custo (de 50 a 75 KB e um gerador para manter) e só cria com o "sim". Na dúvida, não cria. Os motions que
existem hoje são o do [backfill](../../../conceitos/backfill.md), o do [TDD](sdd-e-tdd.md) e o desta página; os
geradores ficam em `.claude/skills/documentation/motion/` e dividem as mesmas primitivas (`kit.py`). O guia completo está em
`.claude/skills/documentation/motion.md`.

## Caminho curto e caminho completo

- **Pequeno, claro e sem risco:** vai direto para a branch, sem iniciativa. A mesma disciplina vale: entender o
  código antes de mudar, testar o que mudou e só dizer "pronto" com a saída de um comando rodado depois da
  última edição.
- **Grande, ambíguo ou arriscado:** o fluxo completo, com iniciativa em
  `docs/sprints/<produto>/<n>-<nome-curto>/`.

## Quando o Claude para e pergunta

Migração ou mudança de dado existente, autenticação, permissão, segredo ou pagamento, dependência nova, mudança de
contrato público, operação destrutiva, deploy, infra ou push para `main`, requisito ambíguo com impacto real,
alteração de teste que já existia e escopo que cresce além do pedido.

## Regras obrigatórias em toda implementação

Estão em `methodology.md` §3. As principais: sem `any`, lint corrigido na fonte (sem `eslint-disable` mudo), sem
código legado e com dado de produção preservado, Object Calisthenics com YAGNI, KISS e DRY, SDD/TDD e comentário só
como exceção.
