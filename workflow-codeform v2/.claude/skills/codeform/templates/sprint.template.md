# Sprint {{NN}} — {{Título da Sprint}}

<small class="doc-updated">Última atualização: {{AAAA-MM-DD}}</small>

<!-- Títulos, rótulos em negrito e valores fixos ficam exatamente como escritos aqui, em pt-BR (outros comandos os
     procuram por este texto); o conteúdo em prosa que você escreve abaixo deles é em pt-BR (regra de idioma de saída da metodologia). -->

## Objetivo da Sprint
{{Explicação narrativa do que esta sprint entrega e por que ela vem nesta posição da ordem lógica.}}

## Dependências
- [PROJECT_CONTEXT.md](./PROJECT_CONTEXT.md)
- Sprint anterior: {{SPRINT_NN-1_*.md ou "nenhuma"}}

## Impacto
<!-- Escrito pelo /codeform:plan antes de qualquer código (§5.1 da metodologia, "lista de impacto"); o /codeform:execute o confirma
     no plano da história e acrescenta o que encontrar. O que a mudança pode afetar além dos arquivos que edita, com o
     `path:linha` de quem usa. Nada numa linha: escreva "nenhum". -->
- **Módulos:** {{outros módulos/serviços que usam o que muda}}
- **Telas:** {{telas que mostram ou chamam o que muda}}
- **APIs e contratos:** {{endpoints, eventos, DTOs, interfaces públicas}}
- **Dados:** {{tabelas/coleções, campos, dados de produção existentes}}
- **Outras features:** {{features que dependem deste comportamento}}
- **Documento de feature:** {{path do documento da feature, ou "nenhum — <motivo>" para docs, ci, chore ou infra (§5.1.1 da metodologia)}}
- **Motion:** {{assunto e página que o mostra, ou "nenhum — <motivo>" (o padrão; critérios em `.claude/skills/documentation/motion.md`)}}

---

## Histórias de Usuário

### 🎫 História 1: **{{COD}}-{{NNN}}** - {{Título da história}}

**Como** {{persona/ator}},
**Quero** {{capacidade}},
**Para** {{benefício/valor}}.

#### Critérios de Aceite:
- [ ] {{Critério observável 1 — comportamento visível/mensurável}}
- [ ] {{Critério observável 2}}
- [ ] {{Critério de qualidade: logs/erros/performance quando aplicável}}
- [ ] {{Testes cobrem o fluxo principal da história (unit/integração — quando aplicável)}}
- [ ] {{Object Calisthenics respeitado nos arquivos modificados (sem `else`, sem primitivos expostos, entidades ≤ 50 linhas)}}

**Task Breakdown:**

#### [{{modulo-ou-area}}]
<!-- Use o módulo/pacote/domínio do projeto (ex.: [auth], [billing], [frontend]) ou a área
     ([Backend], [Frontend], [QA]). Cada task aponta o path do arquivo a criar/modificar e descreve
     o que muda — o mais descritivo possível.
     PATH: use path RELATIVO à raiz do projeto/repo. Evite paths absolutos da máquina
     (`/home/.../`), que apodrecem quando o repo muda de pasta. -->
- [ ] **{{COD}}-{{NNN}}.1** - {{Ação}} em `{{caminho/relativo/do/arquivo}}` — {{detalhe técnico do que muda}}
- [ ] **{{COD}}-{{NNN}}.2** - {{Ação}} em `{{caminho/relativo/à/raiz}}`

#### [Docs]
<!-- Só se o projeto declara documento de feature e a história cria ou altera uma feature (§5.1.1 da metodologia). -->
- [ ] **{{COD}}-{{NNN}}.3** - Criar ou atualizar `{{path do documento da feature, ex.: docs/features/<produto>/<conceito>/README.md}}` — {{o que o documento ganha; data de última atualização}}

#### [QA]
- [ ] **{{COD}}-{{NNN}}.N** - {{Validação/teste a executar}}

---

### 🎫 História 2: **{{COD}}-{{NNN+1}}** - {{Título}}
<!-- Repita o bloco de história quantas vezes precisar. Numere as tasks continuando a sequência. -->

---

## Definition of Done da Sprint
<!-- Os cinco últimos itens são condições fixas de toda sprint (o do documento da feature só quando o projeto o declara); mantenha-os no documento gerado. -->
- {{Condição de negócio 1 que prova que a sprint está pronta}};
- {{Condição de negócio 2}};
- {{lint/typecheck do projeto passa **sem gambiarras**}};
- {{**Documento de feature:** criado ou atualizado, com a data de última atualização — ou "nenhum — <motivo>" (quando o projeto declara documento de feature)}};
- {{todas as tasks e critérios de aceite estão marcados `[x]` com evidência colada}};
- {{**TDD (quando aplicável):** testes escritos antes ou junto do código; os testes escopados da sprint passando (§5.4 da metodologia — a suíte completa roda no `ci:check` do release)}};
- {{**Review (revisor do /codeform:execute):** Object Calisthenics validado; YAGNI/KISS/DRY respeitados; sem `else` desnecessário, primitivo exposto ou getter/setter onde cabe "Tell, Don't Ask"}};
- {{é possível seguir para a próxima sprint sem rediscutir esta base}}.

---

## Flags de risco e paralelização
<!-- Escrito pelo /codeform:plan. O /codeform:execute decide sobre segurança LENDO estas flags: omitir uma flag
     que o diff depois toca é um gap. Flags possíveis: lógica de negócio crítica · superfície de segurança
     (entrada externa, auth, persistência, dados sensíveis, LLM) · API pública ou contrato · migração de dados
     de produção · frontend novo · nenhuma (scaffolding). -->
- **Flags de risco:** {{flags}}
- **Paralelização:** {{bloco e com quem roda em paralelo, ou "nenhuma" + o motivo}}
- **Tier:** {{leve | médio | pesado | crítico}} (tabela no §6.2 da metodologia)

## Decisões e fontes
<!-- §0.11 da metodologia. Preenchido pelo /codeform:plan e pelo /codeform:execute para cada decisão que a issue não deixou
     explícita. Fonte = arquivo `path:linha`, issue/comentário ou link; uma resposta do usuário também vai para a tabela de
     decisões do PROJECT_CONTEXT.md (§13.9) e cita a conversa ou a issue como fonte. -->
- {{decisão}} — **Fonte:** {{`path:linha` | issue #n, comentário | link | a conversa (data)}}
- **Paradas para o usuário:** {{História 1: N · História 2: N}}

## Registro dos gates
<!-- Preenchido pelo /codeform:execute ao final. O /codeform:release bloqueia a branch se estiver vazio. -->
- **Review:** {{rodadas, veredito — ou "dispensado: <motivo>"}}
- **Segurança:** {{veredito e cobertura — ou "não se aplica: <motivo>"}}
- **Achados e correções aplicadas:** {{lista, ou "nenhum"}}
- **Riscos aceitos pelo usuário:** {{severidade + justificativa, ou "nenhum"}}
