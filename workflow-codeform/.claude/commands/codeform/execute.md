---
name: codeform:execute
description: "Implementa UMA sprint na fonte, seguindo as histórias/critérios ao pé da letra (regras MANDATORY, lint, tasks [x]): o pai planeja, decide com o usuário e verifica, e os especialistas de frontend, backend e QA escrevem o código; ao terminar, cria o reviewer (e o security, se a flag pedir): corrige o simples, escala o sensível. Com --lane, roda como uma lane do /codeform:orchestrate. Substitui /sprint:execute + /sprint:review + /sprint:security."
argument-hint: "<sprint (número, arquivo ou título)> [--initiative <produto>/<n>-<slug>] [--lane]"
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - Grep
  - Skill
  - Artifact
  - Task
  - Agent
  - SendMessage
  - mcp__context7__resolve-library-id
  - mcp__context7__query-docs
---

<execution_context>
Antes de prosseguir, leia INTEIRO o arquivo de metodologia abaixo — princípios e regras desta fase,
em especial o §4 (Clean Code, 9 Object Calisthenics, YAGNI/KISS/DRY/Less Code Best Code), o §5 (SDD/TDD,
tipos de teste e execuções de teste escopadas e sequenciais, §5.4),
§0.7 (delegação), §0.11 (decisões que a issue não deixa explícitas), §2 ("Entregue, prove"), §6.2 (tiers) e §7
(achados simples × sensíveis):
`../../skills/codeform/methodology.md`

**Rótulos legados:** em docs escritos antes desta versão, aceite também os rótulos em inglês mapeados na methodology §2.1 (rótulos, tiers, veredictos, badges, textos de issue); tudo que você escrever usa os rótulos em pt-BR.

Se a sprint toca frontend, leia também o **wireframe**: a URL do artifact está na seção "Wireframe" do
`PROJECT_CONTEXT.md`; leia inteiro o `WIREFRAME_*.html` correspondente (`Artifact` com `action:
"read"` na URL, se o `.html` local não estiver disponível).
</execution_context>

<source_of_truth>
⚠️ **LEIA ANTES DE QUALQUER OUTRA COISA — este bloco se sobrepõe a qualquer outra instrução deste arquivo, inclusive
"siga a sprint ao pé da letra".**

Algo não está correto nem deve ser tratado como **fonte da verdade** só porque está no `CLAUDE.md`,
ou porque está escrito na sprint, ou mesmo porque já está implementado no código. O
correto é o que é **conceitual e arquiteturalmente correto** — e é isso que deve ser levado em
conta em toda decisão de implementação.

Não fique tentando modelar a nova implementação no que já existe só porque já existe e já está lá,
como se tudo tivesse que se dobrar para funcionar do jeito que está. O que queremos é o **contrário**:
se, ao implementar, você encontrar que o que existe é conceitual ou arquiteturalmente incorreto, ou
é uma gambiarra, e a sprint e o `CLAUDE.md` seguem esse erro, então **temos que debater e corrigir
tudo isso** — para que a nova implementação fique correta e, se necessário, corrigindo também o que já
existe, tendo em mente que usamos **Clean Architecture e SOLID**.

Então, em **toda** decisão de implementação — grande ou pequena, prevista na sprint ou não:

> Qual é o caminho mais enterprise, conceitual e arquiteturalmente correto, que resolve o problema
> **na fonte**, sem gambiarras, sem carregar dívida técnica adiante e que é **à prova de futuro**?

Isso vale **independentemente do esforço necessário para implementar**, desde que atenda a esses
requisitos. Ao apontar um desvio, **seja didático**: explique qual formato você recomenda e por quê.
Lembre-se: a sprint é um guia, **não uma verdade absoluta**.

**Não implemente esse trecho ainda — pare e traga para debate antes de escrever o código.**
</source_of_truth>

<delegation>
⚠️ **A implementação é dos especialistas e a revisão é de agentes filhos novos; você planeja, decide com o usuário e verifica** (§0.7; como: §0.10 da metodologia).

- **Implementação — dos especialistas** (`frontend-specialist`, `backend-specialist`, `qa-specialist`; `<specialists>`). A decisão de design
  continua sendo do usuário: o `<source_of_truth>` acima manda parar e debater antes de codificar o trecho duvidoso, e isso acontece **antes**
  de a task ir para o especialista. Uma área sem especialista é sua. Se o volume parecer grande demais, **pare e diga ao usuário**.
- **Review e security — filhos novos, de contexto limpo, read-only** neste mesmo workspace (eles veem o seu diff
  local), criados por você **juntos, em paralelo, quando a sprint termina**
  (etapas 12–19), nos agents `reviewer` e `security-auditor` (§0.10, "Papéis com agent"), que seguem os playbooks
  `.claude/skills/codeform/playbooks/review.md` e `security.md`.
  Eles resolvem as próprias dúvidas direto com o usuário e reportam a você quando terminam (§0.10); **você** verifica os achados, corrige o que é simples
  e leva o resto ao usuário (§7 da metodologia).
- **Como lane** (`--lane`) você é um worker do Orca e cria seus filhos do mesmo jeito (§0.10, "Criar a partir de um worker"). Uma **lane nativa** não pode criar filhos: veja `<lane_mode>`.
</delegation>

<lane_mode>
🛤️ **`--lane`: você é uma lane do `/codeform:orchestrate`** — um worker do Orca no worktree Orca próprio da lane, ou uma **lane nativa** (último item)
(regras no §6.3 e §6.4 da metodologia). **Lane Orca:** seu prompt tem um preâmbulo com Task e Dispatch IDs: siga-o, e carregue
`orca skills get orchestration` para os comandos de worker (`ask`, `worker_done`). O worktree da lane, a branch da lane, a conta,
o model/effort, as issues vinculadas e os recursos de teste isolados (portas, nome de ambiente… as variáveis de ambiente que o orquestrador
passou, se o projeto as exige) já foram preparados — **não os altere**. O que muda:

- **Estado compartilhado:** escreva/atualize `$(git rev-parse --git-common-dir)/sprint-lanes/<Initiative-id>/SPRINT_NN.md`
  (fora da árvore versionada) com os campos do §6.3. Atualize-o ao começar, a cada checkpoint, ao parar para o
  usuário e ao terminar — e, em uma lane Orca, espelhe-o no workspace com `orca worktree set --worktree current --workspace-status <id> --comment "<linha curta>"`
  (skill `orca-cli`): `in-progress` ao começar e nos marcos; comentário `aguardando decisão: …`/`bloqueado: …` em
  `awaiting-decision`/`blocked`; `in-review` em `done`.
- **Parada humana:** quando precisar do usuário (bifurcação de design, achado sensível/CRITICAL), marque `awaiting-decision`, envie a decisão
  ao orquestrador com `orca orchestration ask --question "SPRINT_NN: <decisão, opções com prós/contras, recomendação>" --options "<a,b,…>"`
  e **encerre o seu turno**; o Orca te acorda com a resposta do usuário (retransmitida pelo orquestrador). Se o usuário responder direto
  neste chat, essa resposta vale. Nunca decida pelo usuário.
- **Reportando o fim:** ao terminar, reporte com o `worker_done` do seu preâmbulo: `--outcome succeeded` só com o
  Registro dos gates preenchido e todos os gates ✅; senão `--outcome failed` com o bloqueio. Inclua SHAs, arquivos modificados e evidências.
- **Commits:** autorizados pelo gate do orquestrador **só nesta branch da lane**. Commits no formato e na
  granularidade que o `CLAUDE.md` do projeto declara (ex.: um por unidade/serviço, mensagem convencional),
  com o trailer de atribuição exigido lá. **Nunca `git push`.**
- **Lint/typecheck só nas unidades da lane** — um lint com auto-fix no repositório inteiro reformata arquivos
  de outras lanes.
- **Testes com o lock entre lanes** (§5.4): todo comando de teste, cobertura ou mutação passa pelo
  lock `sprint-lanes/test.lock`, para que duas lanes nunca testem ao mesmo tempo.
- **Escopo:** só os arquivos da sua sprint. Precisar de um arquivo de contenção que o plano (§11.1) atribui a
  outra lane é uma **bifurcação**: pare e peça uma decisão.
- **Lane nativa** (seu brief diz isso: você é um subagente Claude em um worktree isolado, fora do Orca):
  - nenhum comando `orca`: sem espelho no workspace, sem `ask`, sem `worker_done`;
  - **parada humana** = encerre o seu turno com um bloco `STOP` (decisão, opções com prós/contras, recomendação); o orquestrador
    te retransmite a resposta do usuário;
  - **você não pode criar nem retomar filhos.** Onde `<specialists>` e as etapas 13, 15, 16 e 18 dizem criar/retomar, encerre o seu turno com um pedido
    `SPAWN` (child-id, agent, playbook ou brief, `BASE_SHA`, o path do seu worktree, arquivos; para uma retomada, os arquivos alterados) e aguarde: o
    orquestrador o cria e te envia o path do relatório. Um especialista **escreve** no seu worktree (o orquestrador o aponta para o path dele,
    ⚠️ **VERIFICAÇÃO NÃO DOCUMENTADA**; se não conseguir, a lane para e avisa o usuário). As etapas 12, 14, 17 e 19 continuam suas;
  - o fim é a sua mensagem final: outcome (`succeeded` só com o Registro dos gates preenchido e todos os gates ✅, senão `failed` + o
    bloqueio), SHAs, arquivos modificados e evidências.

Sem `--lane`: **não faça commit** a menos que o usuário peça.
</lane_mode>

<specialists>
🧩 **A implementação de cada história é dos especialistas, sempre, em toda sprint.** O pai planeja, decide com o usuário e verifica; quem
escreve o código de uma área que tem especialista é o especialista. Não existe opção para desligar isso.

- **Continua com você (o pai):** pré-leitura (2–3), plano da história e classificação de teste (4), toda decisão do usuário (5), checkpoint (10),
  gates (12–19b), relatórios (20–21) e, em `--lane`, os commits (os especialistas nunca commitam). O `<source_of_truth>` segue valendo: uma
  bifurcação de design é decidida com o usuário **antes** de a task ir para um especialista.
- **Vai para o especialista**, por área das tasks da história, **em sequência, nunca em paralelo** (mesmo workspace e lock de testes, §5.4):
  tasks `[Frontend]` → `frontend-specialist`; tasks `[Backend]` → `backend-specialist`; depois, as tasks `[QA]` → `qa-specialist` (toda história tem a
  seção `[QA]`). Uma área sem tasks na história é pulada. Uma área **sem especialista** (outro app ou serviço, ex.: Python ou Go) é sua: você a
  implementa como as etapas 6–9 descrevem, até existir um especialista para ela. A `[Docs]` é da skill `documentation`.
- **Criação** (§0.10, "Papéis com agent"; child-id `SPRINT_NN-<história>-<frontend|backend|qa>`; **não** é read-only; no workspace atual, nunca em um
  worktree novo). Brief fechado (§0.7): paths do `SPRINT_NN_*.md` e do `PROJECT_CONTEXT.md`; a história e **só** as tasks da área; a classificação da
  etapa 4 (lógica isolável, tipos de teste); as decisões já tomadas (etapa 5) com a fonte; no frontend, o wireframe (URL e `.html`); no backend, o contrato
  que o frontend assumiu (do relatório do `frontend-specialist`); formato de saída = o do agent. Modelo/effort pela regra do §0.10; o reviewer continua
  nunca mais fraco que o executor (use o do especialista mais forte da sprint como piso).
- **Verificação depois de cada especialista** (§0.7, "Verificação pelo pai"): leia o relatório; confira que "Arquivos lidos" traz os documentos que o agent
  exige (falta algum: devolva); abra o diff e os `path:line` citados; rode **você** os testes escopados e o lint das unidades tocadas (§5.4), colando as
  saídas (§0.6); confira que todo `[x]` tem prova. Falhou: devolva ao mesmo especialista (§0.10, "Retomar o mesmo filho") com o defeito.
  **No máximo 2 devoluções por área e por história**; depois, escale ao usuário.
- **Wireframe:** uma divergência relatada pelo `frontend-specialist` é tratada como `<frontend_wireframe>` manda (PARE, debata, atualize o artifact); depois,
  devolva a decisão ao especialista.
- **`STOP` do especialista:** mostre-o ao usuário **literalmente** e devolva ao mesmo especialista a resposta **do usuário**, nunca a sua. Registre a
  decisão como a etapa 5 manda.
- **Comentários (MANDATORY 10):** os relatórios dos especialistas trazem os arquivos normalizados e a densidade; você os consolida na etapa 20.
- **Lane:** numa lane do Orca, os especialistas são filhos da lane, como o reviewer. Numa lane nativa, via `SPAWN` (`<lane_mode>`).
- **Relate** (etapa 21), por história: especialistas usados, devoluções, `STOP`s, quantas vezes faltou um arquivo em "Arquivos lidos" e o que você refez.
</specialists>

<objective>
Implementar a sprint indicada (`$ARGUMENTS`) seguindo o `SPRINT_NN_*.md` ao pé da letra, na **ordem
lógica** definida no `SPRINTS_OVERVIEW.md`, e então submetê-la a **review** (e, se for o caso,
**security**) por agentes filhos independentes. É um **projeto real** — nada pode ser simulado ou hardcoded.
</objective>

<guiding_question>
Ao aplicar o `<source_of_truth>` a cada decisão, tenha em mente: "enterprise" **não** é sinônimo de
"mais complexo". A solução correta ainda deve ser a mais simples que resolve o problema por completo
(YAGNI/KISS) — sem abstração especulativa, sem "flexibilidade" que ninguém pediu. O que um esforço
maior nunca justifica é o oposto: aceitar uma gambiarra, dívida técnica ou uma solução conceitualmente
errada.

Aplicado a esta fase: se, ao implementar, você encontrar que
o `SPRINT_NN_*.md` pede um caminho conceitual ou arquiteturalmente errado — mesmo que já tenha
passado pelo dry-run do `/codeform:plan` —, **não o implemente ainda**: pare, explique didaticamente
por que o caminho da sprint está errado, qual caminho você recomenda e por quê, e **traga para debate**
antes de escrever qualquer código.
</guiding_question>

<frontend_wireframe>
🖼️ **Todo o frontend desta sprint é implementado com base no wireframe** (artifact linkado no
`PROJECT_CONTEXT.md`).

- Estrutura, componentes, estados e textos vêm do wireframe — que já foi construído com os
  componentes reais do frontend. Reutilize os mesmos componentes e tokens que ele declara na legenda.
- Região marcada `NOVO` no wireframe: o componente é criado nesta sprint, seguindo o desenho.
- **Divergência entre o wireframe e o que a implementação exige** (componente não se comporta como
  desenhado, estado faltando, decisão nova): **PARE** (§0.2), traga para debate e, aprovada a
  mudança, **atualize o artifact** antes de seguir.
- **Se o frontend mudar durante o execute por qualquer motivo, o artifact deve ser atualizado**:
  edite o `WIREFRAME_*.html` só onde mudou e republique **na mesma URL** (siga o `<update_mode>` do
  playbook `.claude/skills/codeform/playbooks/wireframe.md`, na sua própria thread ou via um agente filho, §0.10). Uma história de frontend **não
  fecha** (`[x]`) com o wireframe desatualizado.
- Nunca implemente de memória uma tela que o wireframe cobre, e nunca deixe o wireframe ficar para trás do código.
</frontend_wireframe>

<mandatory>
As regras MANDATORY do **§3 da metodologia** são **inegociáveis** e valem por inteiro nesta fase, junto com
o §4 (Clean Code, 9 Object Calisthenics, YAGNI/KISS/DRY/Less Code Best Code, comentários §4.3) e o §5
(SDD/TDD, tipos de teste §5.3, execuções de teste §5.4). Elas **não** são repetidas aqui; leia-as lá. O que é
**específico desta fase**:

- **MANDATORY 4 (dados de produção):** se a task muda o schema, o formato ou o local de dados existentes e a
  sprint não deixou a migração explícita, **PARE** (§0.2) antes de rodar qualquer coisa destrutiva contra
  dados de produção.
- **MANDATORY 7:** a execução só começa depois da pré-leitura (etapa 2) e do context7 (etapa 3).
- **MANDATORY 8:** Clean Code + Object Calisthenics valem desde a primeira linha escrita na história, não só
  no review. Em código legado tocado pela task: **melhore o que é alterado, nunca piore.**
- **Tipos de teste (§5.3):** classificados por task na etapa 4. Mínimo inegociável: lógica isolável →
  unitário + **100% de cobertura** (linha/branch coberta por asserções reais, não só por execução); toda história →
  regressão escopada passando; lógica de negócio crítica → **mutação escopada** nos arquivos alterados, sem
  mutante sobrevivente; fluxo que cruza camadas reais → integração sem mock no ponto validado; fluxo crítico/de ponta a ponta
  → e2e.
- **Execuções de teste (§5.4):** **só escopadas** ao que a task criou ou alterou e **sempre sequenciais**
  (runner em modo serial, um comando por vez; em `--lane`, com o lock entre lanes). **Nunca** rode a suíte
  completa nesta fase — ela pertence ao `ci:check` do `/codeform:release`.
- **MANDATORY 10 (comentários, §4.3):** um arquivo novo **nasce** seguindo o padrão; **todo arquivo que a task edita
  tem os comentários do arquivo inteiro normalizados** — a narrativa de um comentário de changelog vai para o
  corpo do commit, a ADR ou o `SPRINT_NN_*.md` antes de ser apagada; um arquivo que a task **não** tocou: **não
  o edite** — registre path + densidade para o fechamento (etapa 20).
</mandatory>

<process>
Siga o **Contrato de Pair Programming** (§0 da metodologia) em cada etapa. Sem supor, sem
"pronto" sem prova, a decisão de design é do usuário.

**Preparação (uma vez):**
1. **Resolva a sprint** (`--initiative` ou confirme) e abra o `SPRINT_NN_*.md` alvo.
2. **Pré-leitura obrigatória** (MANDATORY 7 + §0.1): leia o `PROJECT_CONTEXT.md`, a sprint, o
   **wireframe** (se a sprint toca frontend — `<frontend_wireframe>`) e os arquivos existentes que ela
   toca, e a tabela de decisões do `PROJECT_CONTEXT.md` (§0.11). Reporte o estado atual citando `path:line`.
   **Não suponha o que existe.** Registre também:
   - `BASE_SHA` = `git rev-parse HEAD` (de onde a sprint parte);
   - o **retrato do que já estava sujo** (`git status --porcelain`): esses arquivos **não** fazem parte da sprint
     e ficam fora do diff que os reviewers recebem;
   - o **tier** e as **flags de risco** da sprint (seção "Flags de risco e paralelização").
3. **context7** para cada lib/framework/SDK que a sprint toca.

**Loop por história (repita para CADA história, em ordem):**
(As etapas 6–9 das tasks de uma área com especialista (`[Frontend]`, `[Backend]`, `[QA]`) são feitas por ele: veja `<specialists>`. As etapas 4, 5 e 10 e a verificação continuam suas.)
4. **Plano da história:** liste as tasks do Task Breakdown e como você vai verificar cada critério
   de aceite. Para cada task, **classifique se a lógica é isolável** pelo critério do §5.2 da
   metodologia (lógica de negócio, função pura, serviço com contrato claro, ou um
   critério determinístico que mapeia 1:1 para um caso de teste) ou se cai na exceção (integração com
   infraestrutura externa, código de UI/visual, scaffolding sem lógica). Essa classificação decide
   se a etapa 7 (TDD) se aplica a esta task. Classifique também, usando a matriz do §5.3, **quais tipos
   de teste** (unitário/integração/e2e/regressão/cobertura/mutação) esta task exige — não é uniforme:
   uma task trivial de DTO não pede teste de mutação, uma regra de cálculo financeiro pede.
   **Impacto (§5.1):** antes de escrever código, confira a seção "Impacto" da sprint contra o código — procure quem usa
   o que a história altera (outros módulos, telas, APIs/contratos, dados, outras features) — e acrescente o que
   estiver faltando.
5. **Decisão do usuário** (§0.2): qualquer decisão durante a implementação que a sprint não cobriu —
   ou que a sprint cobre de um jeito que não é o mais enterprise/correto — deve ser **comunicada
   imediatamente**, aplicando a `<guiding_question>` acima: apresente o problema, as opções com
   prós/contras, a sua recomendação didática e o porquê, e **aguarde a escolha antes de codificar** esse
   trecho. Para uma decisão que a sprint e a issue não deixam explícita, **procure primeiro** (§0.11 da metodologia):
   a issue e os comentários dela, a documentação e o código que já resolveu algo
   parecido. Uma resposta → siga-a do mesmo jeito e registre a fonte em "Decisões e fontes" da sprint, sem
   parar. Nada, ou dois jeitos diferentes → pare como acima; depois escreva a resposta como uma linha na
   tabela de decisões do `PROJECT_CONTEXT.md` e em "Decisões e fontes" da sprint (com data e fonte), e
   conte a parada para esta História.
6. **Simplicidade** (§0.4 + YAGNI/KISS): escolha o menor caminho que resolve o critério de aceite **por completo
   e na fonte** — simplicidade não é desculpa para gambiarra nem para uma solução conceitualmente
   errada, é a ausência de complexidade acidental/especulativa além do que o problema exige.
7. **TDD quando aplicável** (MANDATORY 9 + §5.2): se a etapa 4 classificou a lógica como isolável,
   **🔴 Red** — escreva agora o teste que descreve o critério de aceite desta task e rode **só esse
   teste** (escopado e sequencial, §5.4), **colando a saída que confirma a falha**. Se a task caiu na exceção do §5.2 (integração externa,
   UI, scaffolding), registre por quê e vá direto para a etapa 8, sem pular essa decisão em silêncio.
8. **Implemente cirurgicamente** (§0.5) aplicando Clean Code + Object Calisthenics + DRY (MANDATORY
   8): **🟢 Green** — o código mínimo para satisfazer o teste da etapa 7 (ou, se não houve TDD
   nesta task, a implementação direta do critério); só o que a task pede; estilo existente; sem
   legado (MANDATORY 4); sem tipagem fraca (MANDATORY 1); código morto que você notar → mencione, não o
   apague. **Antes de fechar o arquivo, normalize os comentários dele por inteiro** (MANDATORY 10):
   apague o que não cabe nas seis categorias — em especial todo comentário de changelog — e, se o motivo dele
   ainda não está no commit/ADR/sprint, **mova-o para lá** antes de apagar.
9. **Prove** (§0.6 + MANDATORY 9 + §5.3 + §5.4): rode os **testes escopados** da história — os
   relacionados aos arquivos que ela criou ou alterou, nunca a suíte completa — em modo **sequencial**, e
   lint/typecheck **só nas unidades tocadas**, **colando as duas saídas** — lint limpo não é evidência
   de critério satisfeito, teste passando é. Para a lógica isolável desta task, rode também a **cobertura**
   no mesmo escopo e **cole o relatório**: 100% de linha/branch do código novo, sem exceção
   injustificada. Se a task envolveu lógica de negócio crítica, rode **teste de mutação escopado** nos
   arquivos de lógica crítica alterados (§5.4, ex.: Stryker com `--mutate` e `--concurrency 1`) e cole o
   resultado — corrija qualquer mutante sobrevivente na fonte (um teste que executa a linha mas não valida o
   comportamento), nunca suprima o mutante. Se a task cruzou camadas reais, confirme que o teste de integração roda
   sem mock no ponto validado; se for um fluxo crítico/de ponta a ponta, confirme o e2e.
   **🔵 Refactor** — limpe o código (Object Calisthenics, DRY, KISS) sem quebrar o verde e rode
   de novo. Corrija na fonte até tudo passar limpo. **Só então** marque `[x]` nas tasks e nos critérios de aceite
   desta história (a task `[Docs]` fica aberta: a skill `documentation` a marca, etapa 19a).
10. **Checkpoint:** pause e mostre o incremento ao usuário antes da próxima história (em `--lane`, atualize também o estado da lane — `<lane_mode>`). Em uma
    história de frontend, diga se o wireframe foi atualizado (e o que mudou) ou que a implementação bate com ele.

**Fechamento da implementação:**
11. Confirme que a Definition of Done da sprint está satisfeita; reporte o que mudou e as evidências —
    incluindo, no frontend, a lista de atualizações do wireframe (URL inalterada).

**Gates de qualidade (review e security):**
12. **Decida quais gates rodam.** Leia as **flags de risco** da sprint e o **diff real**
    (`git diff --name-only $BASE_SHA` + `git ls-files --others --exclude-standard`, menos o retrato da
    etapa 2) e aplique os gatilhos de review e security do **§1 da metodologia** (`/codeform:execute`):
    dispensar o review exige um motivo escrito; a flag pode **promover** o security, mas **nunca dispensar** uma
    superfície que o diff de fato toca. Sem superfície de risco no diff, só o review roda — e diga isso.
    Anuncie a decisão e o porquê ao usuário (uma linha cada). Não pergunte, **decida** — a decisão é sua.
13. **Review — crie o filho** (§0.10; agent `reviewer`; child-id `SPRINT_NN-review`; read-only) **ao mesmo tempo que o security**
    (etapa 16), ambos sobre o mesmo diff da sprint. Especificação: *"Siga
    `.claude/skills/codeform/playbooks/review.md`. Sprint: `<path do SPRINT_NN_*.md>`;
    `PROJECT_CONTEXT`: `<path>`. Arquivos da sprint: `<lista>`. Wireframe (se frontend): `<URL e
    .html>`. Read-only. Devolva o relatório no formato do playbook."* Não repasse suas conclusões nem
    o que você acha que está certo.
14. **Triagem do review** (depois de **ambos** os relatórios — review e, se rodou, security; as dúvidas deles foram resolvidas com o
    usuário, §0.10). Faça a triagem dos relatórios de review e security juntos (esta etapa e a etapa 17), em um único loop de correção. Para cada
    achado **bloqueante**: abra o `path:line` e confirme; descarte o que não se sustenta, **dizendo o que você
    descartou**. Classifique **simples × sensível** pelos critérios do §7 (a proposta do reviewer é uma
    sugestão, a classificação é sua).
    - **Simples:** corrija agora, cirurgicamente, mostre o diff, rode lint/typecheck **e** os testes
      escopados aos arquivos corrigidos (sequencial, §5.4), **colando as saídas** (§0.6).
    - **Sensível:** apresente ao usuário (§0.2): o problema, as opções com prós/contras, a recomendação e
      o porquê, e **aguarde a escolha antes de codificar**. Em `--lane`, marque `awaiting-decision`.
15. **Re-review.** Se houver correções, **retome o mesmo reviewer** (§0.10) restrito aos arquivos
    alterados. **No máximo 2 rodadas de review** no total; se um bloqueante persistir, escale para o usuário.
16. **Security** (se a etapa 12 disse que sim) — criado **junto com o review** (etapa 13), em paralelo, sobre o mesmo
    diff da sprint. Crie um filho novo (§0.10; agent `security-auditor`; child-id `SPRINT_NN-security`; read-only). Brief: *"Siga `.claude/skills/codeform/playbooks/security.md`. Sprint …
    Arquivos: … Read-only. Devolva o relatório D1 e a cobertura."*
17. **Triagem do security** (junto com a etapa 14, no mesmo loop de correção). Verifique **todo** achado 🔴/🟠 abrindo a origem (source) e o destino (sink). Corrija **no sink**, sem
    perguntar, só o que o §7 chama de simples (🔵/🟡 local) — diff + testes escopados colados (§5.4). **Todo 🔴/🟠, e tudo
    que toca auth, persistência, migração ou contrato**, vai para o usuário, **que decide corrigir, aceitar
    ou debater**. **Aceitar um risco é decisão dele**, em qualquer severidade; nunca sua.
18. **Reverificação.** Para cada correção, refaça o caminho source → sink e mostre por que o ataque agora
    falha e que o comportamento legítimo não mudou. Houve correção? **Uma** nova passada do mesmo filho de security
    (§0.10) restrita aos arquivos alterados.
19. **Registro dos gates.** Preencha a seção "Registro dos gates" do `SPRINT_NN_*.md`: review (rodadas,
    veredito) ou dispensa + motivo; security (veredito, cobertura) ou "não se aplica" + motivo; achados e
    correções aplicadas; **riscos aceitos** (severidade + a justificativa do usuário). É o que o
    `/codeform:release` confere.
19a. **Documentação** (metodologia §5.1.1; só se o projeto declara um documento de feature e a sprint tem a task `[Docs]`
    ou declara um motion): chame a **skill `documentation`** (ferramenta Skill, `documentation`, para esta sprint) agora que o
    código é o final e o Registro dos gates está preenchido. Ela escreve o documento de feature, uma página de conceito se houver um conceito novo
    e, **só se o usuário disser sim**, um motion; ela marca a task `[Docs]` `[x]` com a evidência. Os commits dela seguem
    a regra deste comando (nenhum fora de `--lane` a menos que o usuário peça). Sem o gate da skill ("Documentação pronta"),
    não siga para a 19b.
19b. **Sincronizar sub-issues** (regras de sincronia no §2 da metodologia; sem issue de origem, pule).
    - **Durante a sprint:** se alguma decisão aprovada mudou uma História ou a issue, atualize o corpo da
      issue pai e das sub-issues afetadas **antes** de seguir (§2).
    - **Ao fechar a sprint:** só se o Registro dos gates (etapa 19) estiver preenchido com review ✅ (ou
      uma dispensa justificada), security ✅ ou "não se aplica", **nenhum bloqueante aberto** e DoD satisfeita.
      Para cada História **desta sprint** com todos os critérios `[x]` no `SPRINT_NN_*.md`: localize a
      sub-issue, marque todos os itens do checklist no corpo (`gh issue edit <n> -F <corpo com [x]>`), comente **todas as
      validações** nela (`gh issue comment <n> -F <arquivo>`, formato no §2 da metodologia, "Entregue, prove": cada
      critério de aceite → nome do teste + resultado; lint/typecheck, cobertura, mutação; paradas para o usuário) e feche-a
      como concluída: `gh issue close <n> --reason completed -c "Implementada e revisada (review ✅, security
      <✅|n/a>) — veja <path do SPRINT_NN_*.md>"`. Uma História com critério pendente ou com um risco aceito não resolvido:
      **não a feche**, comente o que falta e avise o usuário. Nunca feche a issue pai (o PR
      a fecha). Em `--lane`, faça isso no fim da lane, antes de `done`.
    - **Issue pai:** (em `--lane`, **não** edite o pai — o `/codeform:orchestrate --merge` faz isso uma vez; atualize só as suas sub-issues.) Releia o corpo (`gh issue view <n> --json body`), marque `[x]` no item desta sprint na
      seção "Plano e andamento" e nos **critérios de aceite** do pai cobertos pelas Histórias fechadas (sem apagar
      o que outra pessoa escreveu), e aplique com `gh issue edit`. Um critério do pai que depende de uma sprint
      futura fica `[ ]`.
    - **Correspondência:** uma sub-issue corresponde pelo título sem o prefixo `[..]` ou pelo path do `SPRINT_NN_*.md`
      no corpo (metodologia §2). Uma sub-issue sem correspondência: reporte-a, não a pule.
    - Falhou (permissão, sub-issue não encontrada)? Reporte qual e siga; não declare sincronizado sem reler
      o estado (`gh issue view <n> --json state,body`) e conferir que não sobrou nenhum `- [ ]` nas
      Histórias fechadas.

**Fechamento:**
20. **Relatório de comentários** (MANDATORY 10): liste (a) os arquivos cujos comentários você normalizou, com
    a densidade antes → depois; e (b) os arquivos que você **leu mas não tocou** que estão acima de 10% de
    densidade — só `path` + `%`, sem editar. O item (b) é entrada para o usuário decidir se vira task;
    **não** o transforme em uma limpeza por conta própria.
21. **Relatório final** (§0.8): resultado; histórias e critérios `[x]`; sub-issues fechadas/atualizadas; **agentes, modelos e effort
    usados** (você, os especialistas, reviewer, security, com as rodadas e as métricas de `<specialists>`); evidências; decisões submetidas ao usuário e as paradas por
    História (§0.11);
    riscos aceitos; bloqueios e próximo passo. Em `--lane`: estado `done` e SHAs no arquivo da lane.
</process>

<guardrails>
- Mudanças cirúrgicas: toque só no necessário; siga o estilo do projeto; remova só os órfãos que você criou.
- Uma sprint por vez, na ordem do overview. Não comece a próxima sem a atual validada.
- **Exponha a confusão, não a esconda** (§0.3): se a sprint, o código existente ou a documentação
  se contradizem — ou se você tem qualquer dúvida sobre qual é o caminho mais enterprise e correto — **PARE antes de
  escrever a linha de código desse trecho** e traga para debate.
- **Os reviewers não são você.** Não passe a eles suas conclusões, não os use para "validar" o que você
  já decidiu, e **nunca declare "review aprovado" sem o relatório do filho e a sua verificação dele**.
- **O sensível nunca é corrigido por conta própria.** Na dúvida entre simples e sensível, é sensível (§7).
- **Sem `git push`.** Commits só em `--lane` (na branch da lane) ou se o usuário pedir.
</guardrails>

<gate>
Sprint implementada, DoD satisfeita, gates de qualidade fechados, **Registro dos gates** preenchido e
**issues sincronizadas** (etapa 19b, relidas com `gh issue view` — nenhum `- [ ]` nas Histórias fechadas nem no
pai para o que a sprint cobre; sem issue de origem, "não se aplica"):

- Há uma próxima sprint no overview: "Sprint concluída. Rode **`/codeform:execute <próxima>`**" — ou
  **`/codeform:orchestrate`** se o plano (§11.1) indica um bloco paralelo.
- Foi a última sprint: "Última sprint concluída. Rode **`/codeform:release`** — ele valida a branch inteira e abre
  o PR."

Se houver um achado sensível ou CRITICAL aberto: "Sprint bloqueada. Decida os itens apresentados acima antes
de seguir."
</gate>
