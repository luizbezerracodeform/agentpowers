# Agentpowers v3 — workflow-codeform

Autonomia para decidir • Evidências para entregar • Risco define rigor.

Base: `luizbezerracodeform/agentpowers`, árvore main `3f14911b6062762077f8d6430ac40c335b1ed739` (workflow-codeform). Este pacote é uma proposta de evolução, não alteração do GitHub. O restante do repositório (socialmedia etc.) fica fora do escopo.

## Comece sem comando obrigatório

- "Me ajude a entender essa issue sem implementar" → `/investigar-codigo` e `/explorar-solucoes`, só leitura.
- "Quero eu mesmo resolver; me dê uma pista" → escolha estudo e use `/estudar-com-perguntas` (Sonnet); perguntas e orientação, sem edição.
- "Vamos implementar juntos" → `/simplificar-solucao` e `/implementar-com-testes` quando aplicável, com participação do dev.
- "Implemente esta demanda" → delegação a especialistas quando útil, sem agentes obrigatórios.
- "Corrija esse bug pequeno" → `/diagnosticar-bug` e `/implementar-com-testes`, evidência focada.
- "Precisamos alterar autorização" → impacto e confirmação específica, testes negativos e revisão independente.
- "Revise este PR" → `/revisar-pr`, só leitura.

## Organização

| Skill | Quando usar |
|---|---|
| `/escolher-proximo-passo` | Quando você tem uma demanda e quer saber por onde começar. |
| `/investigar-codigo` | Para entender o código, a issue e o impacto de uma mudança antes de editar. |
| `/estudar-com-perguntas` | Para chegar à sua própria solução com mentoria, uma pergunta por vez. |
| `/explorar-solucoes` | Para comparar ideias, discutir escolhas e esboçar uma solução. |
| `/planejar-mudanca` | Para definir escopo, critérios de aceite e verificações de uma mudança maior ou incerta. |
| `/diagnosticar-bug` | Para reproduzir um erro e investigar sua causa. |
| `/simplificar-solucao` | Para reaproveitar código existente e reduzir a complexidade da mudança. |
| `/implementar-com-testes` | Para implementar com evidências de que o comportamento esperado funciona, usando TDD quando aplicável. |
| `/validar-fluxo-do-usuario` | Para conferir se a funcionalidade atende aos critérios de aceite em cenários de uso. |
| `/revisar-mudanca` | Para avaliar um plano ou diff e identificar erros e regressões. |
| `/auditar-seguranca` | Para avaliar riscos em autenticação, permissões, dados e integrações. |
| `/revisar-pr` | Para revisar um pull request do GitHub e conferir seus testes em modo somente leitura. |
| `/preparar-entrega` | Para reunir as evidências e conferir se a mudança está pronta para entrega. |
| `/atualizar-documentacao` | Para registrar comportamento, decisões técnicas e instruções de operação. |
| `/dividir-trabalho` | Para avaliar quais partes independentes da demanda podem seguir em paralelo. |
| `/abrir-issue` | Para investigar um relato, buscar duplicatas e publicar uma issue no GitHub após autorização. |

### Agentes

| Agente | Modelo | Responsabilidade |
|---|---|---|
| leitor-de-codigo | Haiku (low) | Leitura ampla somente quando busca local não bastar |
| validador-de-fluxos | Sonnet | Validação de fluxos do usuário, integração e E2E |
| revisor-de-mudancas | Sonnet | Revisão independente em modo somente leitura |
| auditor-de-seguranca | Sonnet | Auditoria de segurança em modo somente leitura |

Sonnet é o padrão recomendado para a sessão principal; Opus é escolha explícita do dev em problemas difíceis. O pacote não troca o modelo principal nem altera preferências globais. O agente principal faz buscas exatas com ferramentas locais, fornece diffs e valida evidências. Claude Code com assinatura Pro/Max basta conforme disponibilidade e franquia; não há chave de API ou provedor extra. Haiku também consome a franquia; não é garantia de economia. O nível effort depende da versão/modelo, verifique em uso.

As skills ficam em arquivos `SKILL.md` e podem ser chamadas pelo menu `/` do Claude Code.

## Instalação e migração (manual e revisável)

1. Faça backup e trabalhe em uma branch local dedicada, preservando o CLAUDE.md e as mudanças do projeto.
2. Consulte o [guia de migração](MIGRACAO.md); integre as regras locais e outros plugins existentes. Integre a pasta `.claude/` na raiz do projeto. Copie os modelos de `docs/templates/` se for usá-los. Mescle o `CLAUDE.md` com as instruções existentes. Não copie indiscriminadamente sobre configurações existentes. Remova exclusivamente os arquivos v2 explicitamente listados após confirmar que não contêm alterações locais.
3. Mescle `.claude/settings.json` com os hooks existentes. O hook Bash usa `jq`. Ele bloqueia commits diretos na `main` e push forçado explícito. Em outras branches, pede confirmação para commits. Também pede confirmação para ações sensíveis reconhecidas, como push, publicação no GitHub, remoção de arquivos e mudanças de infraestrutura.
4. Rode `bash .claude/hooks/proteger-operacoes-git.test.sh`, `bash .claude/hooks/proteger-operacoes-git-entrada-invalida.test.sh`, `python3 .claude/scripts/validar-workflow.py` (Python 3 + PyYAML), `bash .claude/scripts/executar-testes-com-lock.test.sh`. Em novo Claude Code, confira `/agents` (os quatro agentes da tabela acima) e `/skills` ou menu /; solicite uma investigação pequena e uma ampla para testar acionamento, sem edição.
5. Verifique duplicidade com plugins/skills globais (como grill-me, tdd e Ponytail); use a variante de projeto, sem ativar outro workflow obrigatório. Não há instalação de plugins externos neste ZIP.
6. Valide primeiro em branch de teste do projeto; avalie qualidade, uso real e atrito antes de adoção no time.

O lock impede que duas execuções de teste usem os mesmos recursos ao mesmo tempo. Para testes, chame `.claude/scripts/executar-testes-com-lock.sh <comando> [argumentos...]` a partir da raiz ou use o caminho absoluto do script quando estiver dentro da unidade. O runner também precisa estar em modo serial. O lock é compartilhado com lanes v2 e não é removido automaticamente se estiver preso.

O hook cobre padrões conhecidos em chamadas Bash do Claude Code. Comandos executados fora dele, ferramentas externas e ações escondidas dentro de scripts dependem das permissões do ambiente e da política do repositório.

## Referências e decisões desta revisão

Implementações Codeform adaptadas, não cópias integrais/instalações dos plugins oficiais. Inspiradas em Matt Pocock (grill-me/TDD), Ponytail, Codeminer42 (User-QA) e Cloudflare (security-audit). A variante grill-with-docs não foi incluída: o fluxo de documentação do projeto continua sendo a fonte de verdade. Não incluímos Archify/Impeccable, Caveman, Council ou outro orquestrador, pois não foram escolhidos nesta revisão.

- Matt Pocock: https://github.com/mattpocock/skills
- Cloudflare: https://github.com/cloudflare/security-audit-skill
- Vídeo discutido: https://www.youtube.com/watch?v=7VUCPzEKrBI

Referências Claude Code: https://code.claude.com/docs/en/sub-agents e https://code.claude.com/docs/en/skills.
