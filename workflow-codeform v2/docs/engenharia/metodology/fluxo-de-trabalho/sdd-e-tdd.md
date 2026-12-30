# SDD e TDD

<small class="doc-updated">Última atualização: 2026-12-09</small>

Como o código começa e como ele é provado. Fonte de verdade:
[`methodology.md`](../../../../.claude/skills/codeform/methodology.md), §5. O caminho dos comandos que aplicam
isto está em [`fluxo-com-skills-e-commands.md`](fluxo-com-skills-e-commands.md).

## SDD: a especificação é o contrato

SDD (*Spec-Driven Development*) quer dizer que o código nasce da sprint, e não da memória de quem implementa. Os
critérios de aceite de cada história são o contrato de entrega.

Antes de escrever qualquer linha:

1. Ler **todos** os critérios de aceite e as tarefas da história.
2. Começar pelo critério mais difícil.
3. Ao terminar cada critério ou tarefa, marcar `[x]` **com evidência** (saída de teste ou comando).
4. A sprint só está pronta quando todas as histórias têm critérios e tarefas `[x]` com evidência e a Definition of
   Done foi cumprida.

**Lista de impacto, antes do primeiro código:** o que a mudança pode afetar além dos arquivos editados (outros
módulos, telas, contratos, dados). Cada item cita `path:linha` de quem usa o que vai mudar. O `plan` escreve a
lista na seção "Impact" da sprint; o `execute` confirma e acrescenta o que achar.

## TDD: o teste vem primeiro

![Animação em seis cenas sobre TDD, com um caso real: Red, o teste do critério é escrito e falha (35 testes, 29 passam, 6 falham); Green, o mínimo de código faz os 35 passarem; Refactor, o código é limpo e os testes seguem verdes; o ciclo se repete quando a revisão acha um furo, e o novo teste falha antes de ser corrigido; no fim, o teste descreve o critério e o código só existe para fazê-lo passar.](tdd-animacao.svg)

A animação mostra um caso real do repositório: os casos 27 a 35 de `links.test.mjs`, escritos antes do código na sprint que fez o sync de links ler `href`. Antes do código, 6 dos 35 testes falhavam; depois dele, passaram os 35. Um furo achado na revisão voltou ao começo do ciclo: o teste novo falhou primeiro.

| Quando usar TDD | Quando não é obrigatório (teste continua recomendado) |
|---|---|
| Lógica de negócio isolável, funções puras, serviços com contrato claro (entrada → saída), critérios determinísticos que viram casos de teste 1 para 1 | Integração com infraestrutura externa, código de UI ou visual, estrutura inicial sem lógica |

Nunca se muda um teste que já existia para fazê-lo passar.

## Tipos de teste por criticidade

Não todo tipo vale para toda tarefa, mas **nenhuma tarefa fica sem teste**.

| Tipo | Obrigatório quando | Critério |
|---|---|---|
| Unitário | lógica isolável | cobre 1 para 1 cada critério determinístico |
| Integração | a história cruza 2 ou mais componentes reais | sem mock no ponto validado |
| E2E | fluxo crítico (autenticação, pagamento, dado sensível) ou jornada completa | caminho real do usuário |
| Regressão | sempre, ao fim da história | testes dos arquivos alterados passam; em bugfix, um caso que falharia sem a correção |
| Cobertura | lógica isolável | 100% de linhas e ramos do código novo ou alterado, com asserção de comportamento |
| Mutação | lógica crítica (cálculo, regra de domínio, autenticação, financeiro) | só nos arquivos alterados, durante o `execute`; mutante sobrevivente = corrigir o teste |

**Por que 100% e não 80%:** um piso menor deixa ramos de decisão sem teste, e é aí que os bugs de regra de negócio
se escondem. Se uma parte é difícil de cobrir, o sinal é acoplamento, não um motivo para baixar o piso.

## Como rodar os testes

Vale para todo teste fora do `release`:

1. **Só o escopo do que mudou:** os testes dos módulos tocados e dos que os importam, dentro da unidade tocada.
   Nunca a suíte inteira do serviço nem do monorepo.
2. **Sempre em sequência:** um comando de teste por vez, com o runner em modo serial.
3. **Agentes em paralelo não testam ao mesmo tempo:** todo comando de teste passa por um único lock do
   repositório.
4. **Cobertura e mutação** rodam no mesmo escopo.
5. **Suíte completa:** só no `ci:check` do `/codeform:release`, uma unidade por vez.

As particularidades de cada serviço (comando, banco isolado, portas) estão em
[`execucao-de-testes.md`](../../ambientes/execucao-de-testes.md) e nos manuais de
[testes do backend](../backend-patterns/codeform-testes-backend.md).
