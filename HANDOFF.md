# HANDOFF — Agentpowers v3 / Codeform

**Data:** 2026-12-30  
**Responsável pelo produto/metodologia:** Luiz Bezerra  
**Destinatário:** Codex (continuação do trabalho iniciado no ChatGPT)

## 1. Objetivo e contexto

O Agentpowers é a metodologia de desenvolvimento com IA da Codeform, utilizada principalmente no monorepo Lumia. O repositório mais atualizado indicado por Luiz é [luizbezerracodeform/agentpowers](https://github.com/luizbezerracodeform/agentpowers), da conta de trabalho. O pacote em evolução é `workflow-codeform/`.

A v2 tem boas salvaguardas de engenharia, mas o fluxo longo é muito prescritivo: a IA conduz o processo e o desenvolvedor aprova etapas, com pouco espaço para exercitar criatividade, raciocínio e decisões técnicas. Há também preocupação com o consumo de contexto e franquia do Claude: Luiz usa Claude Max 5x; os demais desenvolvedores usam Claude Pro. O fluxo precisa funcionar com essas assinaturas, sem outra API ou provedor.

**Filosofia da v3:** padronizar a qualidade da entrega, não a maneira como o desenvolvedor pensa e resolve problemas. Preservar rigor técnico, documentação e segurança, tornando o processo modular, contextual e proporcional ao risco.

O Codex é usado para continuar o desenvolvimento da metodologia; o runtime pretendido do Agentpowers continua sendo o Claude Code (incluindo extensão do VS Code). Não converter a metodologia para Codex, trocar modelos ou criar outro provedor sem solicitação.

## 2. Insumos e estado do trabalho

- Repositório de referência: https://github.com/luizbezerracodeform/agentpowers
- ZIP mais recente: `agentpowers-v3-atualizada.zip`, contendo `workflow-codeform/` (85 arquivos, incluindo ocultos).
- SHA-256 do ZIP entregue: `f75b2a7f63fc0722a3da8492d31f2fa3bb15691385c599e16da6ce6193cf7e16`.
- Base do snapshot original: árvore main `3f14911b6062762077f8d6430ac40c335b1ed739`. A primeira proposta v3 foi atualizada a partir desse snapshot; **não houve novo fetch na última revisão**.
- A proposta anterior v3 tinha 12 skills e três agentes; a atual tem 15 skills, oito agentes e seis comandos, após restaurar papéis originais e incluir novas capacidades.
- Os arquivos `README.md`, `MIGRACAO.md`, `VALIDACAO.md` e `docs/engenharia/metodology/fluxo-de-trabalho/fluxo-com-skills-e-commands.md` descrevem instalação, migração, evidências e fluxo.
- O desenho conceitual também foi discutido em uma sessão colaborativa do Excalidraw. O fluxo abaixo consolida as decisões mais recentes; não é necessário acessar a sala para continuar.
- **Não houve commit, push, alteração do repositório remoto nem deploy.** A v3 ainda é proposta para revisão/piloto, não uma versão já implantada.
- O snapshot é da metodologia, não dos serviços do Lumia. O monorepo real e as instruções locais de cada módulo precisam ser consultados para migração. Outros diretórios do Agentpowers ficam fora do escopo.

## 3. Comparativo com o Codeform atual (v2)

| Aspecto | v2 | Direção v3 |
|---|---|---|
| Tarefa leve | TDD direto quando pequena/baixo risco | Direto, sem etapas fictícias, risco e intenção definem rigor |
| Caminho longo | brainstorm → plan → execute/orchestrate → release | Capacidades independentes, combináveis |
| Aprovações | Entre fases; dry-run no fluxo longo | Autorizar ações sensíveis, não cada fase/microdecisão |
| Criatividade | IA propõe, dev aprova | Dev pode estudar, codar junto ou delegar |
| Busca | Contextualização ampla por agentes | Busca local primeiro, Haiku para leitura volumosa |
| Especialistas | Backend, frontend, QA, dry-run, CI, review e security | Todos os sete papéis preservados + bulk-reader; uso contextual |
| TDD | Red-green-refactor e cobertura exigida | Preservar e melhorar a qualidade dos testes |
| Segurança | Auditoria e revisão no fluxo | Revisão independente para crítica; segurança conforme superfície |
| Documentação | Produto/site e sprints, templates e convenções | Preservar documentação existente; não criar artefato inútil por ritual |
| Paralelismo | Lanes/Orca, estado, contas e lock | Opcional, apenas trabalho independente; isolamento e lock preservados |
| Entrega | Gate de release, testes/CI, docs e convenções | Mesmos cuidados aplicáveis, sem suíte pesada antes da hora |

Esta comparação descreve a análise anterior, não uma nova inspeção do monorepo em 30/12. Conferir divergências na base real.

## 4. Decisões aprovadas pelo Luiz

1. **Busca local + Haiku via Claude Code.** Sem API extra. O agente principal decide se precisa delegar leitura ampla após tentar busca local; o dev não precisa aprovar cada consulta. A saída do Haiku é evidência compacta, não decisão.
2. **Grill-me + orientação no caminho A1.** Escolhido pelo desenvolvedor. Claude pergunta primeiro como o dev resolveria, faz perguntas relevantes uma por vez, confronta hipóteses com fatos, oferece pistas progressivas e explicações quando necessário. Não entregar a solução cedo por padrão; não editar código no modo estudo.
3. **Ponytail.** Aplicar seus princípios na implementação e revisão: procurar solução existente, evitar abstrações e código desnecessário; privilegiar menor solução correta, sem sacrificar robustez, legibilidade, segurança ou testes.
4. **TDD já é padrão Codeform.** Não criar uma segunda metodologia. Aprimorar a skill existente inspirando-se em Matt Pocock: uma fatia de comportamento por vez; teste que falha pelo motivo certo, implementação mínima, verde, refatoração; testar comportamento público em vez de estrutura interna; mocks somente quando necessários.
5. **User-QA.** Incorporar validação de fluxos e critérios pela perspectiva do usuário; integrar ao qa-specialist.
6. **Security Audit da Cloudflare.** Aproveitar metodologia no security-auditor e audit-security, sem obrigar auditoria completa em toda tarefa. Auditoria profunda e reproduções ativas dependem de autorização e ambiente isolado.
7. **Documentação existente continua.** Manter documentação do site/produto/features, sprints e decisões técnicas. Não adotar grill-with-docs como outro processo; esclarecer linguagem de domínio no grill-me quando necessário e registrar as decisões nos documentos existentes.
8. **Preservar os agentes atuais Codeform.** A primeira proposta teria removido especialistas, dry-run e ci-runner; essa remoção foi revertida no ZIP mais recente.

### Decisões de implementação propostas (não aprovações irrestritas)

- Sonnet recomendado para sessão principal e especialistas; Opus só como escolha explícita do desenvolvedor em casos difíceis. Não alterar modelo principal automaticamente. Haiku para leitura ampla e CI mecânico. Validar seleção e effort na versão instalada do Claude Code.
- Ponytail e User-QA aparecem como skills de projeto próprias (além de seus princípios nos agentes); Grill-me tem ativação manual. São **adaptações Codeform**, não cópias integrais dos plugins originais. A compatibilidade e equivalência com os upstreams precisam de revisão se formos importar partes deles.
- Não incorporar agora Superpowers completo, outras esteiras SDD, Caveman, Council, Token-diet, Archify ou Impeccable. Foram discutidos, mas não selecionados para esta revisão; podem ser avaliados separadamente se necessário.
- O dev pode mudar de modo durante a demanda. Não impor menu ou pergunta de escolha quando a intenção já estiver clara.

## 5. Fluxo ideal (v3)

```mermaid
flowchart TD
  A[Demanda / issue] --> B[Sonnet: busca local e entendimento]
  B --> C{Coleta ampla necessária?}
  C -->|Sim, IA decide| D[bulk-reader: Haiku low, somente leitura]
  C -->|Não| E[Dev escolhe como trabalhar]
  D --> E
  E -->|A - Estudar| F[Sonnet: Grill-me + orientação se escolhido]
  F --> G[Aprendizado / decisão do dev - sem editar]
  G -. Se decidir implementar .-> E
  E -->|B - Implementar junto| H[Sonnet: Ponytail + TDD aplicável]
  E -->|C - Delegar| I[Sonnet: especialistas conforme escopo]
  I --> J[Ponytail + TDD aplicável]
  H --> K[Validação proporcional ao risco]
  J --> K
  K --> L[Review e User-QA conforme necessidade]
  L --> M{Superfície sensível?}
  M -->|Sim| N[Security Auditor + metodologia Cloudflare]
  M -->|Não| O[Checks focados / CI autorizado]
  N --> O
  O --> P[Documentação Codeform aplicável]
  P --> Q[Entrega / PR autorizado]
```

O desenho é uma representação conceitual, **não** uma nova esteira obrigatória. Revisão, QA, segurança, planejamento e documentação podem ocorrer antes ou durante a implementação quando o risco exigir. A classificação de risco precede qualquer ação sensível e deve ser revista se aparecer risco novo. O estudo pode terminar sem código, testes ou PR.

### Risco e autonomia

- **Leve/reversível:** objetivo claro, mudança localizada, rollback simples; busca, solução e prova focada. Review independente opcional.
- **Normal/incerta:** alternativas reais, dependências ou regressão relevante; explore/design/diagnose, plano curto se útil, revisão e testes proporcionais.
- **Crítica:** segurança, auth, pagamentos, dados existentes, contratos públicos, infraestrutura ou efeitos irreversíveis. Mapear blast radius/rollback, confirmar ação sensível, revisão independente, testes adequados e auditoria de segurança quando houver superfície sensível.
- Quantidade de arquivos não mede risco. Uma linha de autorização pode ser crítica.
- Aprovação de uma mudança não autoriza automaticamente publicação nem novas ações sensíveis.

## 6. Arquitetura do pacote entregue

`CLAUDE.md` é o contrato comum enxuto, com referências carregadas sob demanda em `.claude/references/` (risk, lumia, comments), documentação em `docs/`, skills em `.claude/skills/<nome>/SKILL.md`, agentes em `.claude/agents/*.md`.

| Skill (15) | Responsabilidade |
|---|---|
| codeform | Roteamento contextual; não impor ciclo |
| explore | Busca local + bulk-reader somente quando justificado |
| grill-me | Mentoria escolhida pelo dev, somente leitura |
| design | Design, trade-offs, alternativas/protótipo autorizado |
| plan-change | Plano proporcional, incluindo dry-run quando necessário |
| diagnose | Reprodução, hipóteses e causa raiz |
| ponytail | Reuso e simplicidade correta |
| tdd | Testes por comportamento e implementação incremental |
| review-change | Revisão de diff/plano, independência conforme risco |
| user-qa | Fluxos e critérios com evidência, casos não verificados explícitos |
| audit-security | Revisão de fronteiras/ameaças e auditoria proporcional |
| pr-review | Revisão remota somente leitura, issue/diff/CI |
| deliver | Evidência, docs, convenções e entrega autorizada |
| documentation | Docs do produto/site e sprints; conhecimento durável |
| parallel-work | Delegação de blocos realmente independentes |

| Agente (8) | Modelo | Responsabilidade |
|---|---|---|
| bulk-reader | Haiku, effort low | Read/Grep/Glob; mapa de fatos path:linha, hipóteses e lacunas; não escreve |
| frontend-specialist | Sonnet | Frontend Lumia autorizado; design system e padrões existentes |
| backend-specialist | Sonnet | Backend Lumia autorizado; fronteiras canônicas e TDD |
| qa-specialist | Sonnet | User-QA, integração/E2E; só novos testes autorizados, não produção |
| dry-run | Sonnet | Revisão prévia de planos complexos/críticos; somente leitura |
| reviewer | Sonnet | Revisão independente de diff/plano; somente leitura |
| security-auditor | Sonnet | Auditoria independente focada; só leitura, aprofundamento via pai |
| ci-runner | Haiku | Executa receita de checks autorizada; exit code e saída; não corrige |

O agente principal decide quais capacidades técnicas são necessárias, confere evidências decisivas e integra resultados. Especialistas são opcionais, não etapas. Delegação de escrita respeita a escolha do dev e o escopo autorizado; segurança/review independentes seguem o risco. Paralelismo deve possuir ownership disjunto, worktrees isoladas ou Orca disponível e autorizado, com integração e lock de testes. Não inventar API do Orca nem criar múltiplos agentes para tarefa curta. Grokbot pode permanecer como revisor externo pontual, não é dependência da v3.

**Comandos mantidos por compatibilidade:** `/codeform:brainstorm`, `/codeform:plan`, `/codeform:execute`, `/codeform:orchestrate`, `/codeform:release` e `/issue`. São atalhos manuais independentes, sem encadeamento automático. `/documentation` é skill.

## 7. Guardrails Codeform / Lumia (não perder na migração)

- Clean Code, KISS, YAGNI, DRY, Less Code Best Code, Object Calisthenics contextualizados. Sem workaround, abstração prematura, duplicação, código morto, `any`, cast para mascarar tipos, bypass de lint, testes enfraquecidos ou comentários desnecessários. Preservar padrões e fronteiras canônicas dos módulos.
- Perguntar antes de: migração/schema/dados existentes; auth, permissões, segredos, pagamentos; dependência nova; contrato público; infra/deploy; ação destrutiva; alteração de teste preexistente; ampliação de escopo; ambiguidade material. Subagente retorna STOP ao pai, que consulta o dev.
- Sem commit, push, merge, publicação de issue ou PR sem autorização expressa correspondente. Branch parte de development, padrão `<tipo>/<n>-<slug>`, Conventional Commits (um serviço por commit), PR com merge commit conforme política. Nunca push direto em main/development.
- GCS compartilhado entre dev/homolog/prod é **read-only**, inclusive scripts, testes e workers. Nunca ativar `RECONCILE_ORPHANS_APPLY`. Integração só em ambiente isolado/emulador. Nunca testar em dados reais.
- TDD para lógica isolável/bugs, cobertura de 100% de linhas/ramos da lógica isolável nova/tocada no Lumia, com asserções de comportamento. UI/config/docs: evidência adequada, não teste artificial.
- Testes focados, sequenciais, runner serial, lock comum entre worktrees/lanes/agentes. `.claude/scripts/executar-testes-com-lock.sh <comando> [args]` usa o Git common-dir e é compatível com o lock da v2. Não remover lock preso sem consultar. Suíte completa na validação de entrega/CI; checks pesados do lumia-backend só com autorização. Mutação escopada em lógica crítica, conforme política; QA manual de UI quando pertinente.
- Só declarar pronto após executar checks relevantes depois da última alteração e apresentar saída/exit code. Falhas preexistentes e verificações não executadas devem ficar explícitas. Não aprovar PR com bloqueantes.
- Preservar docs/features, docs/sprints e documentação consumida pelo site. Seguir templates/guia de nomes de `docs/README.md`; só marcar sprint/tarefa com evidência. Não inventar sprint em tarefa trivial.
- Hooks e instruções de agente não substituem IAM, permissões reais, CI e regras GitHub; validar guardrails no ambiente real.

## 8. Referências que motivaram a evolução

- [Spotify Portal AI Plugins](https://github.com/spotify/portal-ai-plugins): estudo de skills/fluxo modular, contexto sob demanda e ferramentas especializadas. Usar como referência arquitetural, não copiar método completo.
- [Vídeo Augusto Galego](https://www.youtube.com/watch?v=8Tebdjd9sI4): referência inicial indicada pelo Luiz; se precisar atribuir afirmações específicas, conferir o vídeo/transcrição em vez de inferir.
- [Vídeo Mano Deyvin](https://www.youtube.com/watch?v=7VUCPzEKrBI): levantamento de 32 sugestões; considerar ideias, não popularidade como prova. Trechos: Grill-me e TDD (~1:06–4:15); Superpowers (~6:00); Ponytail (~8:43); limites de economia/Caveman (~9:48); User-QA e Cloudflare (~11:36–12:09).
- [Matt Pocock skills](https://github.com/mattpocock/skills): Grill-me, TDD; skills de documentação não substituem o fluxo Codeform.
- [Ponytail](https://github.com/infoclipsbyj/Ponytail): abordagem de simplicidade e reuso; confirmar upstream/versão antes de incorporar qualquer arquivo.
- Codeminer42: User-QA, ADR setup e threat model; apenas User-QA foi escolhido nesta revisão. Confirmar arquivos/licença oficiais se for incorporar material.
- [Cloudflare security-audit-skill](https://github.com/cloudflare/security-audit-skill): auditoria, verificação independente e evidência; evitar reproduções em produção.
- [Claude Code skills](https://code.claude.com/docs/en/skills) e [subagents](https://code.claude.com/docs/en/sub-agents): conferir compatibilidade real com versão instalada.

## 9. Economia de tokens: o que sabemos e o que não sabemos

O `CLAUDE.md` do snapshot original tinha 37.944 bytes; a v3 atualizada tem 5.019 bytes (aprox. 86,8% menor). É uma redução de tamanho do contexto fixo, **não** medição de tokens totais ou economia de franquia. A primeira v3 tinha 4.325 bytes, mas foi revisada para preservar agentes/contratos e novas capacidades. Haiku também consome franquia. O custo de delegação pode superar a busca direta em tarefas curtas.

Medir v2 vs v3 em piloto: tokens de entrada/saída/cache quando disponíveis, utilização da franquia Pro/Max, tempo até resultado, chamadas Haiku, aprovações, retrabalho, cobertura de critérios e defeitos escapados. Comparar tarefas semelhantes e não prometer percentual de economia de sessão sem evidência.

## 10. Validação já realizada no ZIP

- 15 SKILL.md, oito agentes, seis comandos; frontmatter YAML, nomes, modelos/allowlists, settings JSON e alvos dos comandos verificados.
- Testes originais do guard (GCS, RECONCILE_ORPHANS_APPLY, Git push e convenções) e extras (payload inválido, push protegido) passaram.
- Teste do lock passou para aquisição/liberação em sucesso e falha e preservação do exit code.
- Sintaxe Bash/Python e integridade ZIP verificadas; permissões executáveis preservadas.
- **Não validado:** Claude Code real, invocação de skills/agentes/modelos/effort, Orca real, consumo da franquia, CI e testes do Lumia, comportamento em demandas reais. Ver `VALIDACAO.md`.

## 11. Próximo trabalho no Codex (ordem recomendada, não autorização para publicar)

1. Leia este handoff, instruções AGENTS.md/CLAUDE.md no workspace, README.md, MIGRACAO.md e VALIDACAO.md e confirme qual é o repositório e a branch atual.
2. Extraia o ZIP em uma pasta de comparação, sem sobrescrever a árvore do repo. Confira os arquivos ocultos e compare com a versão atual da conta de trabalho; verificar também diferenças do Lumia real quando acessível.
3. Faça uma revisão crítica de compatibilidade e completude: quais guardrails v2 desapareceram sem decisão? Há conflitos entre regras/agentes/docs? Os agentes filhos recebem o contrato, permissões e contexto necessários? Os comandos continuam opcionais? O lock cobre os caminhos reais? A migração evita remover configurações/docs locais? A documentação está coerente com o que será executado?
4. Confira os SKILL.md upstream pertinentes e licenças caso seja necessário importar material; não instalar plugins externos nem duplicar instruções. Valide a sintaxe/semântica das configurações na documentação atual do Claude Code. Preserve as adaptações acordadas.
5. Mostre diferenças, bloqueantes, recomendações priorizadas e o menor plano de correção. Confirme decisões materiais com Luiz; edições locais somente quando solicitadas e no escopo. Não criar commit, push ou PR sem autorização específica.
6. Após revisão, rodar os checks do pacote:
   ```bash
   bash .claude/hooks/proteger-operacoes-git.test.sh
   bash .claude/hooks/proteger-operacoes-git-entrada-invalida.test.sh
   python3 .claude/scripts/validar-workflow.py
   bash .claude/scripts/executar-testes-com-lock.test.sh
   ```
   Pré-requisitos: Bash, Git, jq, Python 3 + PyYAML. Não instalar dependência nova sem decisão.
7. Fazer piloto no Lumia em branch/ambiente de teste autorizado: estudo sem edição; bug leve com TDD direto; demanda delegada frontend/backend; User-QA de UI; auth/dados com STOP e revisão independente; entrega com docs e evidência. Verificar /agents, /skills e comandos reais, consumo e qualidade.
8. Só recomendar rollout quando o piloto provar segurança, qualidade e liberdade do desenvolvedor. Medir antes/depois, ajustar poucas coisas por vez.

### Mensagem inicial sugerida para o Codex

> Leia o HANDOFF.md e o ZIP agentpowers-v3-atualizada.zip, sem alterar o repositório ainda. Compare a proposta com o Agentpowers atual da minha conta de trabalho e, se disponível, com o fluxo Codeform real do Lumia. Verifique as decisões aprovadas, guardrails, compatibilidade do Claude Code, inconsistências e pontos de melhoria. Entregue um diagnóstico técnico com as diferenças e proposta mínima de próximos passos. Não faça commits, pushes nem PRs. Não transforme a v3 em uma nova esteira obrigatória.

**Princípio final:** liberdade para o desenvolvedor, responsabilidade pela evidência e segurança proporcional ao risco.
