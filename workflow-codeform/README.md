# Agentpowers v3 — workflow-codeform

Autonomia para decidir • Evidências para entregar • Risco define rigor.

Base: `luizbezerracodeform/agentpowers`, árvore main `3f14911b6062762077f8d6430ac40c335b1ed739` (workflow-codeform). Este pacote é uma proposta de evolução, não alteração do GitHub. O restante do repositório (socialmedia etc.) fica fora do escopo.

## Comece sem comando obrigatório

- "Me ajude a entender essa issue sem implementar" → explore + design, só leitura.
- "Quero eu mesmo resolver; me dê uma pista" → escolha estudo e use /grill-me (Sonnet); perguntas e orientação, sem edição.
- "Vamos implementar juntos" → Ponytail + TDD quando aplicável, com participação do dev.
- "Implemente esta demanda" → delegação a especialistas quando útil, sem agentes obrigatórios.
- "Corrija esse bug pequeno" → diagnose/TDD direto, evidência focada.
- "Precisamos alterar autorização" → impacto e confirmação específica, testes negativos e revisão independente.
- "Revise este PR" → pr-review, só leitura.

## Organização

| Capacidade | Uso |
|---|---|
| guide-workflow | orientar a próxima ação, não impor ciclo |
| explore | busca local + bulk-reader Haiku apenas quando necessário |
| grill-me | mentoria escolhida pelo desenvolvedor, uma pergunta por vez |
| ponytail | reuso e menor solução correta durante implementação/review |
| user-qa | validar fluxos e critérios com evidência sob a ótica do usuário |
| design / plan-change | conversar sobre opções e registrar plano se útil |
| diagnose / tdd | causa raiz e implementação com evidência |
| review-change / audit-security / pr-review | revisão proporcional e independente quando aplicável |
| deliver | validar e preparar entrega; publicação só autorizada |
| documentation | preservar documentação do site/produto e das sprints; sem artefato vazio |
| parallel-work | divisão opcional, sem conflito de escrita |

### Agentes preservados + busca econômica

| Agente | Modelo | Responsabilidade |
|---|---|---|
| bulk-reader | Haiku (low) | Leitura ampla somente quando busca local não bastar |
| frontend-specialist | Sonnet | Implementação frontend autorizada |
| backend-specialist | Sonnet | Implementação backend autorizada |
| qa-specialist | Sonnet | User-QA, integração/E2E; somente testes novos autorizados |
| dry-run | Sonnet | Revisão de planos complexos/críticos, somente leitura |
| reviewer | Sonnet | Revisão independente, somente leitura |
| security-auditor | Sonnet | Auditoria focal; aprofundamento autorizado, somente leitura |
| ci-runner | Haiku | Receita de verificações autorizadas; sem corrigir código |

Sonnet é o padrão recomendado para a sessão principal; Opus é escolha explícita do dev em problemas difíceis. O pacote não troca o modelo principal nem altera preferências globais. O agente principal faz buscas exatas com ferramentas locais, fornece diffs e valida evidências. Claude Code com assinatura Pro/Max basta conforme disponibilidade e franquia; não há chave de API ou provedor extra. Haiku também consome a franquia; não é garantia de economia. O nível effort depende da versão/modelo, verifique em uso.

Atalhos `/codeform:brainstorm`, `/codeform:plan`, `/codeform:execute`, `/codeform:orchestrate`, `/codeform:release` continuam manuais e independentes. `/issue` permanece para publicação autorizada. Skills têm arquivo `SKILL.md` reconhecível e são carregadas sob demanda. `/documentation` agora é a própria skill.

## Instalação e migração (manual e revisável)

1. Faça backup e trabalhe em uma branch local dedicada, preservando o CLAUDE.md e as mudanças do projeto.
2. Compare com `MIGRATION.md`; integre as regras locais e outros plugins existentes. Integre a pasta `.claude/` na raiz do projeto. Copie os modelos de `docs/templates/` se for usá-los. Mescle o `CLAUDE.md` com as instruções existentes. Não copie indiscriminadamente sobre configurações existentes. Remova exclusivamente os arquivos v2 explicitamente listados após confirmar que não contêm alterações locais.
3. Mescle `.claude/settings.json` com os hooks existentes. O hook Bash usa `jq`. Ele bloqueia commits diretos na `main` e push forçado explícito. Em outras branches, pede confirmação para commits. Também pede confirmação para ações sensíveis reconhecidas, como push, publicação no GitHub, remoção de arquivos e mudanças de infraestrutura.
4. Rode `bash .claude/hooks/guard.test.sh`, `bash .claude/hooks/guard-extra.test.sh`, `python3 .claude/scripts/validate-agentpowers.py` (Python 3 + PyYAML), `bash .claude/scripts/with-test-lock.test.sh`. Em novo Claude Code, confira `/agents` (8 agentes da tabela acima) e `/skills` ou menu /; solicite uma investigação pequena e uma ampla para testar acionamento, sem edição.
5. Verifique duplicidade com plugins/skills globais (como grill-me, tdd e Ponytail); use a variante de projeto, sem ativar outro workflow obrigatório. Não há instalação de plugins externos neste ZIP.
6. Valide primeiro em branch de teste do projeto; avalie qualidade, uso real e atrito antes de adoção no time.

Para testes, chame `.claude/scripts/with-test-lock.sh <comando> [argumentos...]` a partir da raiz ou use o caminho absoluto do script quando estiver dentro da unidade. O runner também precisa estar em modo serial. O lock é compartilhado com lanes v2 e não é removido automaticamente se estiver preso.

O hook cobre padrões conhecidos em chamadas Bash do Claude Code. Comandos executados fora dele, ferramentas externas e ações escondidas dentro de scripts dependem das permissões do ambiente e da política do repositório.

## Referências e decisões desta revisão

Implementações Codeform adaptadas, não cópias integrais/instalações dos plugins oficiais. Inspiradas em Matt Pocock (grill-me/TDD), Ponytail, Codeminer42 (User-QA) e Cloudflare (security-audit). A variante grill-with-docs não foi incluída: o fluxo de documentação do projeto continua sendo a fonte de verdade. Não incluímos Archify/Impeccable, Caveman, Council ou outro orquestrador, pois não foram escolhidos nesta revisão.

- Matt Pocock: https://github.com/mattpocock/skills
- Cloudflare: https://github.com/cloudflare/security-audit-skill
- Vídeo discutido: https://www.youtube.com/watch?v=7VUCPzEKrBI

Referências Claude Code: https://code.claude.com/docs/en/sub-agents e https://code.claude.com/docs/en/skills.
