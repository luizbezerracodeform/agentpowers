---
name: codeform:plan
description: "Planejar — escrever (PROJECT_CONTEXT + sprints + overview, com plano de paralelização, flags de risco e tier) → [aprovar] → dry-run em um agente filho limpo → [resolver lacunas] → plano aprovado. Substitui /sprint:write + /sprint:dry-run."
argument-hint: "[--initiative <produto>/<n>-<slug>]"
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Bash
  - Task
  - Agent
  - SendMessage
  - mcp__context7__resolve-library-id
  - mcp__context7__query-docs
---

<execution_context>
Antes de prosseguir, leia INTEIROS:
- `../../skills/codeform/methodology.md` — em especial o §0 (Contrato de Pair Programming),
  §0.7 (delegação), §0.11 (decisões que a issue não deixa explícitas), §2 (Paths canônicos), §5.1 (lista de impacto), §5.1.1 (documento de feature)
  e §6 (plano de paralelização e tiers).
- Os três templates que definem o formato exato de cada artefato:
  - `../../skills/codeform/templates/project-context.template.md`
  - `../../skills/codeform/templates/sprints-overview.template.md`
  - `../../skills/codeform/templates/sprint.template.md`
  Artefatos novos sempre usam os rótulos em pt-BR dos templates. Se você atualizar docs escritos antes desta versão, aceite também os rótulos em inglês mapeados na methodology §2.1 (rótulos, tiers, veredictos, badges, textos de issue); tudo que você escrever usa os rótulos em pt-BR.
- O estudo aprovado: a conversa do `/codeform:brainstorm` nesta sessão. Sem um estudo aprovado
  na conversa, **PARE** e diga ao usuário para rodar o `/codeform:brainstorm`.
- O wireframe aprovado (`WIREFRAME_*.html` na pasta da iniciativa e a **URL do artifact**, dada na
  conversa do brainstorm). Leia o HTML inteiro. Se a iniciativa toca frontend e não há wireframe aprovado, **PARE** e
  diga ao usuário para rodar o `/codeform:brainstorm`.
</execution_context>

<source_of_truth>
⚠️ **LEIA ANTES DE QUALQUER OUTRA COISA — este bloco se sobrepõe a qualquer outra instrução deste arquivo.**

Algo não está correto nem deve ser tratado como **fonte da verdade** só porque está no `CLAUDE.md`,
ou porque saiu do estudo do `/codeform:brainstorm`, ou mesmo porque já está implementado no código.
O correto é o que é **conceitual e arquiteturalmente correto** — e é isso que deve ser levado em
conta ao escrever o `PROJECT_CONTEXT.md` e as sprints.

Não fique tentando modelar a nova implementação no que já existe só porque já existe e já está lá,
como se tudo tivesse que se dobrar para funcionar do jeito que está. O que queremos é o **contrário**:
se, ao transformar o estudo em artefatos, você encontrar que o que existe é conceitual ou
arquiteturalmente incorreto, ou é uma gambiarra, e o estudo ou o `CLAUDE.md` seguem esse erro, então
**temos que debater e corrigir tudo isso** — para que a nova implementação fique correta e, se necessário,
corrigindo também o que já existe, tendo em mente que usamos **Clean Architecture e SOLID**.

Então, em toda decisão registrada em qualquer artefato:

> Qual é o caminho mais enterprise, conceitual e arquiteturalmente correto, que resolve o problema
> **na fonte**, sem gambiarras, sem carregar dívida técnica adiante e que é **à prova de futuro**?

Isso vale **independentemente do esforço necessário para implementar**, desde que atenda a esses
requisitos. Ao apontar um desvio, **seja didático**: explique qual formato você recomenda e por quê.
Lembre-se: o estudo e a sprint são um guia, **não uma verdade absoluta**.

**Não escreva o artefato com o desenho errado — pare e traga para debate.**
</source_of_truth>

<delegation>
⚠️ **A escrita é do pai; o dry-run é de um agente filho novo** (§0.7; como: §0.10 da metodologia).

O dry-run roda em um filho de **contexto limpo** e **read-only** (agent `dry-run`, §0.10), seguindo o playbook
`.claude/skills/codeform/playbooks/dry-run.md`. Nada que herde ou copie a conversa: carregaria o
viés de quem escreveu as sprints, e o dry-run existe justamente para discordar. Ele não fala com o usuário:
entrega o relatório, e **você** o verifica, apresenta, coleta as decisões e aplica as atualizações. Um `STOP` vai para
o usuário, e a resposta do usuário volta para o mesmo filho.
</delegation>

<objective>
Transformar o estudo em artefatos prontos para execução — **`PROJECT_CONTEXT.md`** +
**`SPRINTS_OVERVIEW.md`** + um **`SPRINT_NN_TITULO.md`** por sprint — **e validá-los** com um dry-run
independente antes de qualquer linha de código. Além do que o antigo `/sprint:write` entregava, este comando
registra o **plano de paralelização** (PROJECT_CONTEXT §11.1), as **flags de risco** e o **tier** de cada
sprint, que o `/codeform:orchestrate` e o `/codeform:execute` consomem.

Esses artefatos são o contrato que o `/codeform:execute` vai seguir **ao pé da letra**. Por isso
**nenhuma dúvida pode virar lacuna na sprint escrita**: se surgir qualquer ambiguidade, informação
faltando ou decisão com mais de um caminho válido durante a escrita, **PARE imediatamente, debata com o usuário
e só continue depois de resolvido** — nunca preencha uma seção com suposição, placeholder disfarçado ou
"decisão a definir depois".
</objective>

<guiding_question>
Toda decisão registrada no `PROJECT_CONTEXT.md` ou em uma sprint — princípios de engenharia (§3),
árvore de arquivos, task breakdown — deve passar pelo filtro do `<source_of_truth>` antes de ser
escrita.

Estamos em **dev, mas a produção já existe**: a regra de sem legado/sem compatibilidade vale para
**código** — nada aqui deve preservar uma implementação antiga ou compatibilidade "para não quebrar
nada"; o que a iniciativa substitui deve ser mapeado para remoção, não para coexistência. Isso
**não** vale para **dados**: o que já está em produção deve ser **preservado** — toda sprint que
muda o schema, o formato ou o local de dados existentes deve mapear a **migração** desses dados, nunca
a perda ou o descarte deles.

Aplicado a esta fase: se, ao transformar o estudo em artefatos, você perceber que a análise anterior
levou a um desenho conceitualmente errado, **não escreva esse desenho só porque foi o que saiu do
estudo do `/codeform:brainstorm`** — pare, explique didaticamente por que está errado, qual caminho você recomenda e
por quê, e **traga para debate** antes de registrá-lo no `PROJECT_CONTEXT.md` ou em uma sprint.
</guiding_question>

<process>
## Parte 1 — Escrita (pai)

### Fase A — PROJECT_CONTEXT.md

1. **Localize/crie `docs/sprints/`** na raiz do projeto atual (§2 da metodologia). O nome da pasta da
   iniciativa segue o padrão do §2 da metodologia: `<n>-<slug>` ou, se o projeto agrupa iniciativas por produto, `<produto>/<n>-<slug>`
   (o `<produto>` vem da tabela prefixo × pasta do projeto; prefixo fora da tabela: **PARE e pergunte**); se a pasta já existe (criada no brainstorm), use-a. Se houver dúvida
   sobre qual é a raiz do projeto (ex.: um monorepo com vários `package.json`), **PARE e confirme com
   o usuário** em vez de assumir uma pasta.
   **Issue (pasta nova).** Se a sessão começou de uma issue e a pasta da iniciativa **acabou de ser criada** (não existia), comente o path relativo nela: `gh issue comment <n> --body "Pasta da iniciativa: `docs/sprints/<Initiative>/`"` (sempre o path completo, com `<produto>/` se houver). Pasta já existente = já comentada, não repita. Sem issue, pule.
2. **Crie `docs/sprints/<Initiative>/PROJECT_CONTEXT.md`** seguindo o template importado, seção por
   seção, a partir do estudo aprovado no `/codeform:brainstorm` (conversa). **Nenhuma seção marcada `(obrigatória)` no template
   pode ficar vazia ou com placeholder** — isso inclui, entre outras, o objetivo final (§2), os
   domínios e sprints candidatas (§6), o fluxo final (§8), a árvore de arquivos impactados (§9), as
   fases de implementação (§11) e a síntese final de "onde queremos chegar / como chegaremos lá" (§14).
   Se o estudo da fase anterior não tiver informação suficiente para preencher alguma seção
   obrigatória, **pare e pergunte** em vez de inventar (veja guardrails).
3. **Wireframe (iniciativa com frontend):** preencha a seção "Wireframe" (§2.1 do template) com a **URL do
   artifact** e o path do `.html`. Sem a URL, **pare e peça-a** — o `/codeform:execute` (e o seu
   reviewer) partem dela. Toda task de frontend nas sprints cita a região/estado do wireframe
   que implementa, e cada componente marcado `NOVO` vira uma task própria. Se a iniciativa não toca
   frontend, escreva "Não se aplica — sem frontend" na seção.
4. **Remova** os comentários de instrução do template (`<!-- -->`) e os placeholders `{{...}}`.

### Fase B — Sprints

5. **Quebre em sprints priorizando o paralelismo** (§6.1 da metodologia): ao desenhar histórias e sprints,
   **sempre procure** a divisão em que o maior número possível delas seja independente — áreas, serviços e
   arquivos disjuntos, contratos combinados antes (interface/tipo/schema em uma sprint de fundação curta) para que o
   resto rode lado a lado. Uma dependência só existe se for **real** (a sprint B consome algo que a A entrega);
   "ordem natural" ou conforto não é dependência. Cada sprint continua **testável sozinha**.
   **Paralelize também no nível da história.** Para cada par de histórias que cairia na mesma sprint,
   pergunte: (a) os paths das tasks são disjuntos? (b) a única dependência é um contrato (interface, tipo de
   resultado, DTO, assinatura de use case) que pode ser fixado antes? Se (a) e (b) valem, **separe-as em
   sprints diferentes** e fixe o contrato em uma sprint de fundação curta (ou na primeira sprint do bloco); elas
   viram lanes paralelas. A unidade de uma lane continua sendo a sprint: não existe lane por história.
   Agrupe histórias na mesma sprint só quando houver uma dependência **real** de implementação (uma consome o
   comportamento da outra, não só o contrato) ou um arquivo compartilhado que não pode ser dividido, nunca por
   afinidade de tema. Registre no `PROJECT_CONTEXT` §11.1, para cada história mantida junta, o motivo
   (qual arquivo ou comportamento impede a separação). Contrapeso: mais sprints paralelas significam mais RAM e mais
   decisões para o usuário; não fragmente além do que os paths disjuntos provam.
6. **Escreva um `SPRINT_NN_TITULO.md` por sprint** seguindo `templates/sprint.template.md`:
   - cabeçalho (objetivo da sprint + dependências, incluindo a sprint anterior);
   - histórias `### 🎫 História N: **{{COD}}-{{NNN}}** - Título` no formato **Como/Quero/Para**;
   - **Critérios de Aceite** com checkboxes `[ ]`, observáveis e verificáveis (não "deve validar", mas "rejeita X quando Y"). Se um critério só puder ser escrito de forma vaga porque o comportamento esperado não está claro no estudo, **PARE e pergunte** — um critério vago é uma lacuna disfarçada;
   - **Task Breakdown** por módulo/área, cada task `{{COD}}-{{NNN}}.M` apontando para o path do arquivo
     (**relativo à raiz do projeto**) e o detalhe técnico do que muda. Se você não sabe qual arquivo
     uma task deve atingir, **PARE** — não aponte um path "provável";
   - a seção **Impacto** (metodologia §5.1): o que a sprint pode afetar além dos arquivos que edita — outros módulos,
     telas, APIs/contratos, dados, outras features e o documento de feature — com o `path:line` de quem usa;
     escrita antes de existir qualquer código, "nenhum" quando uma linha não tem nada;
   - **documento de feature** (metodologia §5.1.1, só se o projeto declara um): uma sprint que cria ou altera uma
     feature ganha uma task `[Docs]` com o path do documento; uma sprint sem feature (docs, `ci`, `chore`, infra) escreve
     "Documento de feature: nenhum — <motivo>" em "Impacto"; toda sprint também escreve a linha `Motion:` ali (`nenhum — <motivo>`,
     o padrão, ou `<assunto> (página: <path>)`; os critérios estão em `.claude/skills/documentation/motion.md`);
   - a seção **Decisões e fontes** (metodologia §0.11): cada decisão que a issue não deixou explícita, com sua
     fonte (as respostas do usuário também vão para a tabela de decisões do `PROJECT_CONTEXT.md`), e as paradas para o usuário até aqui;
   - a **Definition of Done** da sprint.
7. **Valide a coerência (e o paralelismo):** toda dependência declarada entre histórias/sprints precisa de uma
   justificativa concreta (o que uma entrega e a outra consome); sem justificativa, remova-a ou
   redesenhe para que rodem em paralelo. Também: nomes de campo/entidade compartilhados entre histórias de sprints
   diferentes devem ser consistentes; dependências entre sprints devem estar explícitas nas seções
   "Dependências" de cada arquivo. Qualquer inconsistência encontrada aqui (nome divergente, dependência
   implícita, uma sprint que assume algo que outra sprint ainda não entrega) é motivo para **PARAR e
   debater** antes de seguir para a Fase C — não ajuste em silêncio escolhendo uma das versões.

### Fase C — SPRINTS_OVERVIEW.md

8. **Escreva `docs/sprints/<Initiative>/SPRINTS_OVERVIEW.md`** (ordem oficial de implementação, regra de
   execução, resultado esperado), linkando cada `SPRINT_NN_*.md` gerado na Fase B. Se a ordem lógica
   entre sprints admite mais de uma sequência válida, **PARE** e apresente as alternativas antes de
   fixar uma.


### Fase D — Plano de paralelização, flags e tier

9. **Flags de risco e tier em cada sprint.** Preencha a seção "Flags de risco e paralelização" do
   `sprint.template.md`: as flags (lógica de negócio crítica · superfície de segurança — entrada externa,
   auth, persistência, dados sensíveis, LLM · API pública ou contrato · migração de dados de produção ·
   frontend novo), a **paralelização** e o **tier** (`leve|médio|pesado|crítico`, tabela de complexidade no §6.2 da
   metodologia, com base nas flags e no tamanho). **O execute decide sobre segurança lendo essas flags** —
   uma flag omitida é uma lacuna: na dúvida, declare-a.
10. **Plano de paralelização** (PROJECT_CONTEXT §11.1, contrato do §6.1): o veredito `serial` exige uma
    justificativa escrita (qual arquivo/contrato o impede) — se o desenho saiu serial, refaça a
    quebra a partir da etapa 5 antes de aceitá-lo. Extraia os **paths de todas as
    tasks** de cada sprint, **calcule você mesmo as interseções** entre as sprints candidatas a paralelismo,
    nomeie os **arquivos de contenção** com um **dono único**, defina os **blocos** e a **ordem de merge**, e dê o
    **veredito** (`serial|parcial|total`). Interseção não vazia, ou contenção sem dono único = **serial**.
    Se houver mais de um desenho de blocos válido, **PARE** e apresente as alternativas (§0.2). Espelhe
    os blocos na seção "Blocos de execução" do `SPRINTS_OVERVIEW.md`.
    **Formato do §11.1: diagrama de traços (ASCII, bloco ```text), nunca tabela e nunca Mermaid**, com os
    blocos, as setas `|`/`v`, as sprints paralelas lado a lado, a linha `merge: SNN -> SMM`, o tier entre
    colchetes e, abaixo, a lista "Paths que as tasks tocam". Siga o modelo em
    `templates/project-context.template.md` §11.1.
11. **Apresente** a lista de sprints, a ordem, os blocos, o veredito, o tier de cada uma e o path dos
    artefatos.

### Gate 1 — aprovação dos artefatos
Sem aprovação explícita, o dry-run **não** roda. As correções do usuário voltam pelas etapas 2–10 só no que
mudou.

## Parte 2 — Dry-run (filho limpo)

12. **Crie o filho** (§0.10; agent `dry-run`; child-id `plan-dry-run`; read-only). Especificação: *"Siga `.claude/skills/codeform/playbooks/dry-run.md`.
    Iniciativa: `docs/sprints/<Initiative>/`. Leia inteiros o `PROJECT_CONTEXT.md`, o `SPRINTS_OVERVIEW.md` e
    todos os `SPRINT_NN_*.md`, e o wireframe, se houver. Valide também o plano de paralelização (§11.1).
    Read-only: não altere nada. Devolva o relatório D1 e a cobertura."* Não repasse suas conclusões nem o
    estudo: o filho precisa discordar com a cabeça limpa.
13. **Verifique o relatório.** Todo item ❌/⚠️ que cita um trecho: abra o trecho e confirme que ele existe e que o
    problema se sustenta. Descarte o que não se sustenta, **dizendo ao usuário** o que descartou e por quê.
    Um `STOP` do filho vai para o usuário e a resposta do usuário volta para ele (§0.10).
14. **Apresente o relatório D1 ao usuário** (§0.8): resumo executivo, tabela de lacunas que exigem decisão,
    decisões pendentes por sprint, resultado da validação do plano de paralelização. **Aguarde a
    aprovação** — nada é escrito antes disso.

### Gate 2 — o usuário resolve as lacunas

15. **Aplique as atualizações aprovadas** nos `SPRINT_NN_*.md`, no `PROJECT_CONTEXT.md` e no
    `SPRINTS_OVERVIEW.md`. **Nunca apague** decisões registradas — reescreva-as ou complemente-as.
16. **Revalidação.** Releia as seções alteradas. Se a mudança alterou o plano de paralelização, os tiers
    ou mais de três sprints, **retome o mesmo filho** (§0.10) restrito às seções alteradas. Reporte:
    ✅ Pronto para execução | ⚠️ Itens pendentes de decisão do usuário.
17. **Registre o estado do plano** na seção "Estado do plano" do `SPRINTS_OVERVIEW.md` (`Dry-run: ✅
    aprovado em <data>`): é o que o `/codeform:orchestrate` confere antes de despachar.
18. **Sub-issues (só com o plano ✅ aprovado e uma issue de origem).** Primeiro, liste as sub-issues que o pai já
    tem (§2 da metodologia): se o plano foi refeito, **atualize** as existentes (corpo) em vez de duplicar,
    e atualize também o corpo da issue pai se o plano mudou informação dela. Para cada
    `### 🎫 História N` nos arquivos `SPRINT_NN_*.md` sem sub-issue, crie uma sob a issue pai, **só para o acompanhamento do usuário**:
    - título e corpo vêm do template de sub-issue/História do repositório, se existir um em
      `.github/ISSUE_TEMPLATE/` (mesma leitura do `/issue` §3). Uma regra de título que depende do pai
      (ex.: prefixo): **copie-a do título da issue pai**. Sem template: título = título da história precedido do
      prefixo `[..]` do pai, se ele tiver um; corpo = critérios de aceite como checklist + o path do
      `SPRINT_NN_*.md`. Não copie o conteúdo da sprint: o arquivo é a fonte da verdade;
    - `url=$(gh issue create -t ... -F <file.md>)`, depois vincule-a ao pai:
      `gh api repos/{owner}/{repo}/issues/<parent>/sub_issues -F sub_issue_id=$(gh api repos/{owner}/{repo}/issues/<n> -q .id)`;
    - **Board:** se o `CLAUDE.md` do projeto diz que sub-issues não ficam no board (ou como tratar um
      "auto-add"), siga-o logo depois de criar e vincular e releia o board para confirmar. Sem essa regra, não
      mexa no board;
    - não salve os números das sub-issues nos arquivos; liste-os ao usuário. Sem issue de origem, pule.
</process>

<guardrails>
- **Sem código de produto.** Só documentação de planejamento.
- **Contrato de Pair Programming** (§0): leia o que é real e cite `path:line`; exponha confusões e suposições.
- **A decisão é do usuário** (§0.2): como quebrar as histórias, nomes de campos, desenho dos blocos — em
  toda bifurcação, **PARE**, apresente as opções e aguarde a escolha.
- **Sem legado (código), dados preservados (produção):** o que a iniciativa substitui é mapeado para
  remoção; dados já em produção têm a sua **migração** como task própria — nunca remoção sem preservação.
- **Decisão que o estudo e a issue não deixam explícita** (metodologia §0.11): primeiro procure na
  issue e nos comentários dela, na documentação e no código que já resolveu algo parecido. Uma resposta → mesmo
  jeito, com a fonte na sprint. Nada, ou dois jeitos → **PARE e pergunte**; a resposta vira uma linha na
  tabela de decisões do `PROJECT_CONTEXT.md` e em "Decisões e fontes" da sprint, e a parada é contada.
- **Não invente campos nem regras** sem marcá-los como suposição no corpo da história ou do
  `PROJECT_CONTEXT.md`. Falta informação para uma seção obrigatória? **Pare e pergunte.**
- **Paralelismo que o plano não prova não existe.** Interseção de paths calculada por você, não presumida;
  na dúvida, serial.
- **O dry-run não é seu.** Você não o roda na sua própria thread, não passa suas conclusões para ele e não
  reescreve a sprint antes do Gate 2.
- **Exponha a confusão, não a esconda** (§0.3): terminar de escrever todas as sprints e só então levantar
  dúvidas é tarde demais — a lacuna já se materializou em um artefato que o execute vai seguir ao pé da letra.
- **Não faça commit, não faça push.**
</guardrails>

<gate>
Com o plano **aprovado** (✅ Pronto para execução), aponte a rota pelo veredito do §11.1:

- `serial`: "Plano aprovado, sem paralelismo. Rode **`/codeform:execute SPRINT_01`** (e as demais, na
  ordem do overview)."
- `parcial` ou `total`: "Plano aprovado, com blocos paralelos. Rode **`/codeform:orchestrate`** no Orca — ele
  despacha os blocos independentes; as sprints seriais (e todas elas, fora do Orca) passam pelo `/codeform:execute`."

Se houver itens pendentes: "Resolva as lacunas listadas acima antes de iniciar a execução."
</gate>
