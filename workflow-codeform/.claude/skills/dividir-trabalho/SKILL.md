---
name: dividir-trabalho
description: "Avalia se vale delegar blocos independentes a subagentes/Orca e como integrar com limites claros, sem orquestração obrigatória."
---
# Paralelismo opcional

Antes de delegar trabalho de escrita, comprovar independência: arquivos/ownership disjuntos, contratos acordados, nenhuma dependência de resultado do outro. Evitar overhead de agentes para trabalho curto ou encadeado. Para leitura, preferir um leitor-de-codigo Haiku e resultado compacto.

Se o humano optar por paralelizar, explicar divisão, modelo, limite e integração antes de iniciar. Usar worktrees isoladas ou workers Orca quando disponíveis e autorizados; nunca inventar API do Orca, nem editar concorrentemente a mesma árvore. Se não houver isolamento, executar em série. Cada brief tem objetivo, limites, arquivo/área, critérios e retorno. Proibido commit/push/merge sem autorização, inclusive por filhos.

Use frontend-specialist/backend-specialist/validador-de-fluxos somente conforme escopo; não force lanes para cada especialidade. Todos os comandos de teste (inclusive CI runner) passam por .claude/scripts/executar-testes-com-lock.sh em modo serial. Integrador valida diff combinado, conflitos e testes; não confiar no veredito de cada worker. Qualquer risco novo volta ao humano. Não provisionar infraestrutura ou conta adicional para isso.
