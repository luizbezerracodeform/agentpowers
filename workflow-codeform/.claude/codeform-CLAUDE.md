# Workflow

## Como trabalhar
- Responda ao usuário em português do Brasil (pt-BR). Os artefatos gerados (arquivos de `docs/sprints/`, notas de wireframe, comentários em issues) também são escritos em pt-BR; os corpos de issue e PR seguem o idioma do repositório, como os comandos definem. Títulos, rótulos de campo e valores fixos desses artefatos são em pt-BR, exatamente como nos templates, assim como o conteúdo em prosa. Identificadores de código ficam como foram escritos originalmente, e as convenções de commit ficam como já definidas.
- Entenda antes de mudar: leia o código e siga o fluxo real. Reaproveite o que já existe antes de escrever.
- TDD quando a lógica é isolável (critério no §5.2 da methodology): teste falhando (rode e veja falhar) → o mínimo para passar → refatorar.
- Testes: só os do que mudou (escopados) e um por vez (sequenciais). Suíte completa só no `ci:check` do `/codeform:release` (§5.4 da methodology).
- Nunca diga "pronto" sem a saída de um comando rodado depois da última edição.
- Código: KISS, YAGNI, DRY, menos código é melhor. Apagar vale mais que acrescentar.

- SEMPRE explique em duas camadas, nesta ordem: (1) versão simples — direta, literal, humana, didática e objetiva, sem metáfora ambígua e sem jargão não explicado (o usuário é AUTISTA); (2) versão técnica, rotulada. As duas não podem se contradizer.
- SEMPRE termine toda resposta (skills/commands incluídos) com um TL;DR no FIM (2-3 linhas), na mesma linguagem direta, literal e simples.

## Trilha leve × fluxo completo
- Maior, ambíguo ou arriscado: `/codeform:brainstorm` → `/codeform:plan` → `/codeform:execute` (ou `/codeform:orchestrate`, no Orca, para blocos paralelos) → `/codeform:release` (entender → TDD com princípios → reviewer isolado). Regras do ciclo: `.claude/skills/codeform/methodology.md`.

## SEMPRE pare e pergunte antes de
- Migration, mudança de schema ou mudança em dados existentes
- Auth, permissões, segredos, pagamento
- Nova dependência
- Mudança de contrato de API pública
- Operação destrutiva, deploy, infra, push para a main
- Requisito ambíguo com impacto real
- Mudar um teste que já existia (nunca mude um teste para fazê-lo passar)
- Escopo crescendo além do que foi pedido

## Agentes filhos
- Dentro do Orca, um agente filho é um worker do Orca; fora dele, um subagente do Claude (como: `.claude/skills/codeform/methodology.md` §0.10).
- Paralelize só trabalho independente (áreas distintas, arquivos disjuntos). Na dúvida, sequencial.
- Dê a cada filho: objetivo, limites e formato de saída.
- Os papéis fixos (`reviewer`, `security-auditor`, `dry-run`, `ci-runner`) têm agent em `.claude/agents/` (tabela em `methodology.md` §0.10, "Papéis com agent").
