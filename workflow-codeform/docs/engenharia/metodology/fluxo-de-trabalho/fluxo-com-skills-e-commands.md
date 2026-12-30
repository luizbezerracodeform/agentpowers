# Fluxo de trabalho Agentpowers v3

<small class="doc-updated">Última atualização: 2026-12-30</small>

O desenvolvedor escolhe como trabalhar; o risco regula o rigor. Nenhum modo implica autorização para ações sensíveis.

```mermaid
flowchart TD
  A[Demanda] --> B[Sonnet: busca local]
  B --> C{Coleta ampla necessária?}
  C -->|Sim| D[leitor-de-codigo Haiku: leitura e resumo]
  C -->|Não| E[Dev escolhe modo]
  D --> E
  E -->|Estudar| F[Estudar com perguntas: Sonnet]
  F --> G[Aprendizado / decisão do dev]
  G -. Se decidir implementar .-> E
  E -->|Implementar junto| H[Sonnet: Simplificar solução e implementar com testes]
  E -->|Delegar| I[Sonnet: especialistas conforme escopo]
  I --> J[Simplificar solução e implementar com testes]
  H --> K[Validar conforme risco]
  J --> K
  K --> L[Revisar mudança ou validar fluxo do usuário conforme necessidade]
  L --> M{Superfície sensível?}
  M -->|Sim| N[Security Auditor + metodologia Cloudflare]
  M -->|Não| O[Checks focados / CI autorizado]
  N --> O
  O --> P[Documentação Codeform aplicável]
  P --> Q[Entrega ou PR autorizado]
```

Não é uma sequência obrigatória. Busca ampla e uso de Haiku são decisões da IA; o dev escolhe mentoria, colaboração ou delegação e autoriza ações sensíveis. Sonnet é o modelo principal recomendado; Opus é escolha explícita. Design, diagnóstico, plano curto, dry-run (plano complexo), paralelismo e documentação são capacidades conforme necessidade. Se o pedido já for claro, não mostrar menu nem pedir aprovações de fase.

TDD permanece padrão da lógica isolável, incluindo cobertura exigida; `/simplificar-solucao` preserva os testes e controles. `/validar-fluxo-do-usuario` confere critérios e fluxos quando pertinente. Revisão independente é obrigatória para crítica; segurança independente quando superfície sensível. Auditoria completa exige autorização e ambiente isolado. CI runner Haiku executa receita aprovada, não julga. Testes passam pelo lock único compatível com as lanes v2. Docs do site/produto e sprints existentes são mantidos; tarefas triviais não exigem sprint artificial.

Contrato comum em CLAUDE.md; matriz de risco em .claude/references/avaliacao-de-risco.md. Os comandos antigos são atalhos individuais, sem encadeamento automático.
