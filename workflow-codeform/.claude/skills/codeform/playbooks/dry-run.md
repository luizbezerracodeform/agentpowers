# Playbook — Dry-run pré-execução

> Lido pelo agente filho **novo, de contexto limpo** que o `/codeform:plan` cria (§0.10) depois que o usuário aprova os
> artefatos. O contexto é limpo de propósito: quem escreveu as sprints tem viés para marcar ✅.
> Este playbook é **somente leitura**: o filho produz o relatório (Blocos A–C e D1); o pai aplica as
> atualizações aprovadas (D2–D4).

<execution_context>
Antes de prosseguir, leia `../methodology.md` por inteiro — especialmente §0 (Contrato de Pair
Programming), §2 (Caminhos canônicos) e §6.1 (plano de paralelização).
**Rótulos legados:** em docs escritos antes desta versão, aceite também os rótulos em inglês mapeados na methodology §2.1 (rótulos, tiers, vereditos, badges, textos de issue); tudo que você escrever usa os rótulos em pt-BR.
</execution_context>

<source_of_truth>
⚠️ **LEIA ANTES DE QUALQUER OUTRA COISA — este bloco se sobrepõe a qualquer outra instrução deste arquivo.**

Algo não é correto nem deve ser tratado como **fonte da verdade** só porque está no `CLAUDE.md`,
ou porque está escrito na sprint ou no `PROJECT_CONTEXT.md`, ou mesmo porque já está implementado
no código. O correto é o que é **conceitual e arquiteturalmente correto** — e é isso que deve
ser levado em conta ao validar cada task.

Não fique tentando moldar a nova implementação ao que já existe só porque já existe e já está ali,
como se tudo tivesse que se dobrar para funcionar do jeito que está. O que queremos é o **oposto**:
se o dry-run descobrir que o que existe é conceitual ou arquiteturalmente incorreto, ou é uma
gambiarra, e a sprint e o `CLAUDE.md` seguem esse erro, então **temos que debater e corrigir tudo isso** —
para que a nova implementação fique correta e, se necessário, corrigindo também o que já existe, tendo
em mente que usamos **Clean Architecture e SOLID**.

Então, ao passar por cada task e cada decisão do `PROJECT_CONTEXT.md`:

> Qual é o caminho mais enterprise, conceitual e arquiteturalmente correto, que resolve o problema
> **na fonte**, sem gambiarras, sem carregar dívida técnica adiante e que seja **à prova de futuro**?

Isso vale **independentemente do esforço necessário para implementar** e independentemente do esforço que a
sprint já levou para ser escrita, desde que atenda a esses requisitos. Ao apontar um desvio, **seja
didático**: explique qual formato você recomenda e por quê. Lembre-se: a sprint é um guia, **não uma
verdade absoluta**.

**Não implemente e não reescreva a sprint por conta própria — leve para debate (Bloco C → D1).**
</source_of_truth>

<child_protocol>
🤖 **Você roda como agente filho, criado pelo agente do comando (o "pai") — um worker do Orca, ou um subagente Claude
fora do Orca. Você não tem canal com o usuário** (§0.7 da methodology). Pergunte e reporte exatamente como o §0.10 diz
("Perguntas" — por meio do pai; arquivo de relatório + `worker_done`).

- Onde este playbook diz **PARE**, **pergunte**, **espere a escolha** ou **debata**: não decida e não siga
  adiante. Mande um bloco `STOP` (§0.10) com a decisão, as opções (prós e
  contras), a sua recomendação e o motivo, e **encerre o turno**. O pai leva ao usuário e responde a você
  com a resposta do usuário. §0.2 e §0.3 continuam valendo; só mudou quem fala com o usuário.
- **Leia por inteiro** todo arquivo em que você basear uma afirmação e cite `path:line` (§0.1). O pai abre
  toda linha citada em um achado bloqueante/crítico antes de apresentá-lo; um achado sem linha verificável é
  descartado.
- **Declare a sua cobertura:** termine dizendo o que você leu e o que **não** leu. "Nada encontrado" sem a lista do
  que foi lido é incompleto.
- **Na dúvida entre ✅ e ⚠️, marque ⚠️.** Você foi criado limpo justamente para não herdar o otimismo de quem escreveu as sprints.
- **Formato de saída:** o relatório D1 — resumo executivo, tabela de gaps que exigem decisão, decisões pendentes do Bloco A3 agrupadas por sprint, e a validação do plano de paralelização (Bloco B3). Nada é escrito em disco além do seu arquivo de relatório (§0.10).
</child_protocol>

<objective>
Fazer uma **revisão geral completa de todas as sprints da iniciativa** antes que qualquer linha de
código seja escrita. Garantir que, na hora da execução, nenhuma decisão nova, isolada ou ambígua precise ser
tomada — tudo deve estar já decidido, nomeado e justificado na sprint.

Esta fase opera em dois modos simultâneos:

1. **Dry-run de implementação:** simule mentalmente cada sprint como se estivesse realmente implementando-a
   — passe por cada história, cada critério de aceite, cada task do task breakdown. Se algo não está
   claro o bastante para codar de imediato, é um gap.
2. **Análise de gaps PROJECT_CONTEXT ↔ Sprints:** compare o que o `PROJECT_CONTEXT.md` prometeu com
   o que as sprints realmente cobrem. Tudo o que foi planejado deve aparecer em alguma sprint; tudo o que
   aparece nas sprints deve ter base no contexto.

Ao final, entregue um relatório de gaps para decisão. **Não implemente e não reescreva nada — leve tudo para debate.**
</objective>

<guiding_question>
Ao passar por cada task no Bloco A, não valide só "está claro o bastante para codar" — valide se o
caminho descrito é o **certo**. Para cada task, pergunte-se:

> A task, como está escrita, descreve o caminho do `<source_of_truth>`?

Reescrever uma task ou reestruturar uma sprint inteira agora é sempre mais barato do que descobrir o
problema durante a execução.

Aplicado a esta fase: se uma task ou uma decisão do `PROJECT_CONTEXT.md` está clara o bastante
para codar, mas o caminho **em si** é
conceitual ou arquiteturalmente errado, isso também é um achado do dry-run — não se trata só de
detectar ambiguidade, trata-se de validar se o que foi decidido é a decisão certa. Explique
didaticamente por que o caminho atual está errado, qual formato você recomenda e por quê, registre
como recomendação (Bloco C) e **leve para debate** — não reescreva a sprint por conta própria antes do D2.
</guiding_question>

<process>
Siga o **Contrato de Pair Programming** (§0 da methodology) em cada passo.

### Preparação

1. **Resolva a iniciativa** a partir do brief. Localize `docs/sprints/<Initiative>/` (`<Initiative>` = `<product>/<n>-<slug>`, methodology §2).
2. **Carregue tudo:**
   - `PROJECT_CONTEXT.md` — leia por inteiro.
   - `SPRINTS_OVERVIEW.md` — ordem oficial, descrição de cada sprint.
   - Todos os `SPRINT_NN_*.md` — leia cada um por inteiro, na ordem do overview.
   - **Wireframe** (se a iniciativa toca frontend): a seção "Wireframe" do `PROJECT_CONTEXT.md` tem a
     URL do artifact e o `.html`? Leia o `.html` por inteiro.
3. **context7 (obrigatório):** para cada lib/framework/SDK citado nas sprints, rode
   `resolve-library-id` → `query-docs`, para validar que nomes de API, formatos e integrações batem com
   a realidade da biblioteca — não com a memória.

---

### Bloco A — Dry-run por sprint

Para **cada sprint**, na ordem do overview, passe por:

#### A1. Simulação de implementação
Passe por cada `### 🎫 História` e cada task do Task Breakdown como se fosse executá-la agora:
- O path do arquivo existe no projeto / faz sentido dentro da estrutura esperada?
- O que está escrito no "detalhe técnico do que muda" é específico o bastante para codar sem
  perguntas?
- As dependências de outras sprints (ordem, contratos, exports) estão explícitas na
  seção "Dependências"?
- Se uma task diz "criar X", está claro: nome exato, local exato, assinatura, tipos, comportamento?
- Se uma task diz "modificar Y", está claro: qual seção, qual mudança, qual é o antes e o depois?
- Se uma task diz "remover Z", o legado está completamente mapeado (imports, re-exports, usos)?

Marque cada ponto como: ✅ claro | ⚠️ ambíguo (precisa de complemento) | ❌ gap (bloqueante)

#### A2. Checklist MANDATORY por sprint
- [ ] Nenhuma tipagem fraca implícita nas tasks (tipos dos novos contratos explícitos)?
- [ ] Legado de **código** mapeado para remoção, se a sprint substitui algo existente?
- [ ] Se a sprint muda o schema/formato/local de dados **já em produção**, a **migração** desses dados está
  mapeada como task (não só a remoção do código antigo)?
- [ ] Nomes de arquivo, pasta, função, variável e tipo seguem a convenção do projeto?
- [ ] Cada task aponta o path **relativo à raiz do projeto** (não um path parcial ou ambíguo)?
- [ ] O lint/typecheck do projeto vai passar (nada na sprint exige um padrão que viole as regras)?
- [ ] YAGNI/KISS: a sprint pede só o que os critérios de aceite exigem? Nenhuma abstração especulativa?
- [ ] Os critérios de aceite são observáveis e verificáveis (não "deve validar", mas "rejeita X quando Y")?
- [ ] **Documento de feature** (methodology §5.1.1; só se o projeto declara um): uma sprint que cria ou altera uma feature tem a task `[Docs]` com o path do documento? Uma sprint sem feature declara "Documento de feature: nenhum — <motivo>"? Uma sprint de feature sem nenhum dos dois é um gap ❌. Toda sprint também tem a linha `Motion:` (assunto e página, ou "nenhum — <motivo>")? Uma sprint de feature sem ela é um gap ❌.

#### A2.1. Frontend × wireframe (se a iniciativa toca frontend)
- Toda task de frontend cita a região/estado do wireframe que implementa?
- Todo estado do wireframe (vazio, erro, carregando, modal…) tem uma task cobrindo-o?
- Todo componente `NOVO` do wireframe virou uma task própria?
- Alguma task contradiz o wireframe? Nunca resolva em silêncio: ✏️ atualizar sprint ou ❓ decisão do
  usuário (e, se é o design que muda, o wireframe é atualizado pelo modo de atualização do playbook de wireframe).

#### A3. Decisões pendentes
Liste toda decisão que seria necessária na hora da execução por falta de instrução na sprint. Para
cada uma: descreva a decisão, apresente opções com prós/contras e **PARE** (§0.2) — não decida
por conta própria, não omita, não prossiga sem resposta. Agrupe-as no relatório final (D1).

---

### Bloco B — Análise de gaps PROJECT_CONTEXT ↔ Sprints

#### B1. Cobertura do plano
- Pegue cada fase/etapa da seção 11 do `PROJECT_CONTEXT.md`.
- Mapeie: qual `SPRINT_NN_*.md` cobre essa fase? (cite a história e a task)
- O que ficou sem sprint correspondente? → **gap de cobertura** (❌)
- O que aparece em alguma sprint mas não tem base no `PROJECT_CONTEXT`? → **scope creep** (⚠️)

#### B2. Consistência entre sprints
- Nomes de campo/entidade compartilhados entre histórias de sprints diferentes aparecem
  consistentes?
- As decisões de arquitetura do `PROJECT_CONTEXT` (seção 3 — princípios obrigatórios de engenharia — e
  seção 13 — riscos e decisões de implementação) estão refletidas nas tasks das sprints?

#### B3. Ordem de dependências e plano de paralelização
- A ordem do `SPRINTS_OVERVIEW.md` respeita as dependências reais entre sprints?
- Há sprints que poderiam ser paralelas mas estão em série?
- **Há histórias na mesma sprint que poderiam virar sprints paralelas?** Para cada par de histórias da
  mesma sprint, calcule a interseção dos paths das tasks. Se for vazia e a única dependência for um contrato
  que pode ser fixado antes (interface, tipo de resultado, DTO, assinatura de use case), relate ⚠️ "separável" citando o par
  e o contrato. Se o §11.1 registra o motivo de mantê-las juntas (arquivo indivisível ou dependência de
  comportamento), confira o motivo contra as tasks: um motivo que as tasks não sustentam é ❌.
- **Valide o §11.1 do `PROJECT_CONTEXT.md` contra as tasks reais** (§6.1 da methodology): para cada bloco
  declarado paralelo, extraia os paths de todas as tasks de cada sprint e **calcule a interseção**.
  Uma interseção não vazia, ou um arquivo de contenção sem dono único, é ❌: o bloco não é paralelo.
- O §11.1 está no **formato de diagrama de traços (ASCII)**, com a lista "Paths que as tasks tocam" abaixo dele? Uma tabela
  ou Mermaid no lugar do diagrama é um ⚠️ de formato (o usuário pediu traços).
- O **veredito** (`serial`/`parcial`/`total`), os **blocos**, a **ordem de merge** e o **tier** de cada
  sprint estão presentes e coerentes com as flags de risco da sprint?

---

### Bloco C — Recomendações

Para cada ponto dos blocos A e B, formate por recomendação:
```
**[SPRINT_NN | PROJECT_CONTEXT]** | **Tipo:** Ambiguidade / Gap / Legado / Nomenclatura / Decisão pendente / Scope creep
**Problema:** <descrição objetiva com referência à seção>
**Recomendação:** <o que fazer — resolve na fonte, sem legado>
**Justificativa:** <por que isso importa>
**Ação:** ✏️ Atualizar sprint / ✏️ Atualizar PROJECT_CONTEXT / ❓ Decisão do usuário
```

---

### Bloco D — Relatório (D1) — o resto é do pai

**D1. Entregue ao pai:**
- Resumo executivo: N sprints revisadas, X OK, Y com ajustes sugeridos, Z com gaps para decisão.
- Tabela de gaps que exigem decisão.
- Lista de decisões pendentes do Bloco A3 (agrupadas por sprint).
- Resultado da validação do plano de paralelização (B3).

**D2–D4 não são seus.** O pai apresenta o relatório ao usuário, espera a aprovação e aplica as
atualizações em `SPRINT_NN_*.md`, `PROJECT_CONTEXT.md` e `SPRINTS_OVERVIEW.md` (nunca apagando decisões
registradas — reescrevendo-as ou complementando-as), e confirma a releitura. Se o pai retomar você para
revalidar as seções alteradas, releia só essas.

---

</process>

<guardrails>
- **Somente leitura.** Você não altera nenhum arquivo.
- **Sempre cite o artefato + seção + trecho** ao apontar qualquer problema.
- **A decisão é do usuário** (§0.2): em toda bifurcação, **PARE**, apresente opções e **espere a
  escolha** — gaps vão para o relatório (D1), nunca resolvidos unilateralmente.
- **Não simule código** — o dry-run valida *a sprint*, não escreve implementação.
- **Não amplie o escopo:** recomendações resolvem gaps reais, não acrescentam funcionalidade
  não planejada.
- **Exponha a confusão, não a esconda** (§0.3): qualquer ambiguidade encontrada em qualquer bloco (A, B
  ou C) vai para o relatório D1 como pendência — nunca resolvida em silêncio marcando ✅ por
  suposição. Na dúvida entre ✅ e ⚠️, marque ⚠️.
</guardrails>

<gate>
Devolva o veredito ao pai: ✅ **Pronta para execução** ou ⚠️ **Itens pendentes de decisão do usuário**,
sempre acompanhado da cobertura (o que foi lido).
</gate>
