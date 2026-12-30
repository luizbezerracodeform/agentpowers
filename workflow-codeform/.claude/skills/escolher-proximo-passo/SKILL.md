---
name: escolher-proximo-passo
description: "Ajuda a escolher a próxima capacidade do Agentpowers v3 quando uma demanda chega, respeitando liberdade do desenvolvedor e rigor por risco."
---
# Escolher como trabalhar

Identificar se o desenvolvedor quer estudar, implementar junto ou delegar. Se a intenção estiver clara, não pedir escolha extra; se estudo foi escolhido, aplicar `/estudar-com-perguntas` quando ele pedir. Identificar objetivo, critérios, escopo e risco conforme `.claude/references/avaliacao-de-risco.md`. Não exigir artefatos nem gates fixos. Se o usuário já indicou uma capacidade, respeitar. Se pediu orientação, sugerir somente o próximo passo útil, com justificativa curta.

Capacidades combináveis: `/investigar-codigo` para investigação, `/explorar-solucoes` para alternativas/protótipo, `/planejar-mudanca` para plano, `/diagnosticar-bug` para bug, `/simplificar-solucao` para simplificar e reaproveitar, `/implementar-com-testes` para implementação com evidência, `/validar-fluxo-do-usuario` para validação de fluxos do usuário, `/revisar-mudanca` e `/auditar-seguranca` para revisão, `/preparar-entrega` para entrega, `/atualizar-documentacao` para conhecimento durável, `/dividir-trabalho` para blocos realmente independentes.

Uma demanda leve pode terminar em uma conversa ou TDD direto; normal pode combinar exploração e revisão; crítica exige aprovação específica e prova proporcional, não cinco comandos. Sem transições automáticas. Se risco mudar, atualizar a decisão.

Modo de delegação escolhido: se útil, chamar frontend-specialist, backend-specialist ou validador-de-fluxos conforme escopo; não forçar todos. Use dry-run para planos complexos/críticos quando revisão prévia agregar; ci-runner para comandos mecânicos autorizados. O principal conserva responsabilidade por integração e decisões. Sem agentes em cascata ou troca automática para Opus. Sonnet é recomendação padrão, não troca de modelo automática.
