# SPRINTS OVERVIEW — {{NOME_DA_INICIATIVA}}

<small class="doc-updated">Última atualização: {{AAAA-MM-DD}}</small>

<!-- Títulos, rótulos em negrito e valores fixos ficam exatamente como escritos aqui, em pt-BR (outros comandos os
     procuram por este texto); o conteúdo em prosa que você escreve abaixo deles é em pt-BR (regra de idioma de saída da metodologia). -->

{{Este arquivo organiza a sequência oficial de sprints da iniciativa descrita em}}
[PROJECT_CONTEXT.md](./PROJECT_CONTEXT.md).

{{As sprints foram ordenadas para permitir:}}
1. {{implementação incremental}};
2. {{validação técnica por camadas (cada sprint é testável antes da próxima)}};
3. {{motivo específico da iniciativa}}.

## Ordem oficial de execução
1. [SPRINT_01_{{TITULO}}.md](./SPRINT_01_{{TITULO}}.md) — {{resumo de uma linha}}
2. [SPRINT_02_{{TITULO}}.md](./SPRINT_02_{{TITULO}}.md) — {{resumo}}
<!-- ... todas as sprints, na ordem lógica de implementação -->

## Blocos de execução
<!-- Espelha o §11.1 do PROJECT_CONTEXT. Sprints do mesmo bloco são paralelas (/codeform:orchestrate);
     os blocos rodam em sequência. Plano `serial`: um bloco por sprint. -->
| Bloco | Sprints | Paralelas? | Ordem de merge |
|---|---|---|---|
| A | SPRINT_01 | não | — |
| B | SPRINT_02 ∥ SPRINT_03 | sim | SPRINT_02 → SPRINT_03 |

## Estado do plano
- **Dry-run:** {{⚠️ pendente | ✅ aprovado em AAAA-MM-DD}} <!-- o /codeform:orchestrate exige ✅ -->

## Lanes
<!-- Só quando o /codeform:orchestrate despacha um bloco paralelo: ele preenche esta tabela com os valores que o Orca criou
     (lidos depois do start, nunca reconstruídos a partir de um padrão) e todo passo seguinte os usa. Caso contrário, omita esta seção. -->
| Bloco | Sprint | Worktree id do Orca | Branch | Conta | Modelo · effort · motivo | Task / Dispatch |
|---|---|---|---|---|---|---|

## Regra de execução
<!-- Mantenha as duas regras fixas abaixo no documento gerado. -->
- {{Nenhuma sprint começa antes de a anterior ter seus critérios de aceite **validados** e marcados `[x]`.}}
- {{Cada sprint roda via `/codeform:execute <sprint>` (ou, num bloco paralelo, via `/codeform:orchestrate`, no Orca) seguindo as regras MANDATORY; review e segurança acontecem dentro do execute.}}
- {{regra adicional específica da iniciativa, se houver}}.

## Resultado esperado ao final da sequência
{{Ao final da Sprint N, o projeto deve ter:}}
- {{entrega 1}};
- {{entrega 2}};
- {{entrega final que materializa o objetivo do PROJECT_CONTEXT}}.
