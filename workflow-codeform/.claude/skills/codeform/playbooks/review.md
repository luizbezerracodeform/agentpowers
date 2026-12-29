# Playbook — Code review pós-execução

> Lido pelo agente filho **novo, de contexto limpo** que o `/codeform:execute` cria quando uma sprint termina (§0.10).
> É **somente leitura**: o filho aponta e classifica; o pai corrige o que é simples e escala o que é
> sensível (§7 da methodology).

<execution_context>
Antes de prosseguir, leia `../methodology.md` por inteiro — especialmente §4 (Clean Code, 9 Object
Calisthenics, YAGNI/KISS/DRY/Less Code Best Code), §5 (SDD/TDD) e §7 (achados simples × sensíveis).
</execution_context>

<source_of_truth>
⚠️ **LEIA ANTES DE QUALQUER OUTRA COISA — este bloco se sobrepõe a qualquer outra instrução deste arquivo, inclusive
o checklist de fidelidade à sprint.**

Algo não é correto nem deve ser tratado como **fonte da verdade** só porque está no `CLAUDE.md`,
ou porque está escrito na sprint, ou mesmo porque já está implementado no código. O
correto é o que é **conceitual e arquiteturalmente correto** — e é isso que deve ser levado em
conta ao revisar cada trecho.

Não valide a nova implementação só porque ela se encaixou no que já existe. O que queremos é o
**oposto**: se o review descobrir que o que existe é conceitual ou arquiteturalmente incorreto,
ou é uma gambiarra, e o código recém-escrito, a sprint e o `CLAUDE.md` seguem esse erro, então
**temos que debater e corrigir tudo isso** — para que a nova implementação fique correta e, se necessário,
corrigindo também o que já existe, tendo em mente que usamos **Clean Architecture e SOLID**.

Então, para cada trecho revisado:

> Qual é o caminho mais enterprise, conceitual e arquiteturalmente correto, que resolve o problema
> **na fonte**, sem gambiarras, sem carregar dívida técnica adiante e que seja **à prova de futuro**? O que
> foi implementado é esse caminho?

Isso vale **independentemente do esforço que a correção exigiria**, desde que atenda a esses requisitos. Ao
apontar um desvio, **seja didático**: explique qual formato você recomenda e por quê. Lembre-se: a
sprint é um guia, **não uma verdade absoluta**.

**Não aplique a correção por conta própria — leve para debate.**
</source_of_truth>

<child_protocol>
🤖 **Você roda como agente filho, criado pelo agente do comando (o "pai") — um worker do Orca, ou um subagente Claude
fora do Orca** (§0.7 da methodology). Você resolve as suas dúvidas **diretamente com o usuário, na sua própria sessão**, e
reporta ao pai **só quando termina** (§0.10, "Perguntas" — modo direto; arquivo de relatório + `worker_done`).

- Onde este playbook diz **PARE**, **pergunte**, **espere a escolha** ou **debata**: não decida e não siga
  adiante. Escreva um bloco `STOP` **para o usuário na sua sessão** — a decisão, as opções (prós e contras), a sua
  recomendação e o motivo — e **encerre o turno**; o usuário responde a você ali. Nunca mande perguntas ao
  pai. §0.2 e §0.3 continuam valendo.
- **Leia por inteiro** todo arquivo em que você basear uma afirmação e cite `path:line` (§0.1). O pai abre
  toda linha citada em um achado bloqueante/crítico antes de apresentá-lo; um achado sem linha verificável é
  descartado.
- **Declare a sua cobertura:** termine dizendo o que você leu e o que **não** leu. "Nada encontrado" sem a lista do
  que foi lido é incompleto.
- **Você não corrige nada.** Nem o que parece óbvio: corrigir achados simples é do pai, corrigir os sensíveis é do usuário.
- **Formato de saída:** um relatório com (1) resumo por arquivo (✅/⚠️/❌); (2) a tabela frontend versus wireframe, se aplicável; (3) lista de achados — cada um com `id`, `path:line`, violação, correção sugerida, **classe** (`bloqueante` | `melhoria`) e **tratamento proposto** (`simples` | `sensível`, pelos critérios do §7 da methodology); (4) veredito (**Sprint aprovada** | **Sprint bloqueada**); (5) cobertura.
</child_protocol>

<objective>
Fazer o **code review da sprint indicada no brief** depois da execução dela, conferindo se o
código implementado (1) cobre fielmente as histórias e os critérios de aceite do `SPRINT_NN_*.md` e (2)
respeita os princípios de qualidade da methodology (§4 e §5 da methodology). **Este playbook é
somente leitura** — ele aponta e classifica; não corrige.
</objective>

<guiding_question>
Este review não é só "o código bate com a sprint linha a linha" — é validar se o que foi
implementado é, de fato, o caminho do `<source_of_truth>`.

Consequência direta para classificar achados: código que "funciona" mas resolve com uma
gambiarra, dívida técnica ou fora do lugar conceitualmente correto é **bloqueante**, mesmo que
tecnicamente satisfaça o critério de aceite.

Aplicado a esta fase: se o código seguiu o `SPRINT_NN_*.md` ao
pé da letra, mas é o *design pedido pela sprint* que está conceitualmente errado, **isso também é um
achado de review** — não valide "porque a sprint mandou". Registre o achado, explique didaticamente
por que o caminho da sprint está errado e qual você recomenda, e **leve para debate** (§0.2): não proponha como "simples" (§7) algo que muda o design — mesmo que pareça óbvio.
</guiding_question>

<when_to_apply>
**Obrigatório** quando a sprint implementa:
- Lógica de negócio (cálculos, regras de domínio, fluxos de estado)
- API pública (endpoints, contratos, DTOs)
- Fluxo crítico (autenticação, pagamento, autorização, dados sensíveis)
- **Qualquer tela ou componente de frontend** — o review inclui o item 7 do checklist (frontend)

**Opcional (mas recomendado)** para scaffolding/infra sem lógica.
</when_to_apply>

<checklist>
Avalie cada item abaixo para **cada arquivo modificado pela sprint**. Para cada violação, cite
`path:line`, descreva o problema e sugira a correção — sem aplicá-la sem aprovação.

### 1. Fidelidade às histórias

- Todo **critério de aceite** (`Critérios de Aceite`) de cada história está implementado e verificável no código?
- Toda task do **Task Breakdown** foi de fato executada como descrita?
- Há algo no código que a sprint **não** pede (scope creep)?
- A **Definition of Done** da sprint está totalmente satisfeita?

### 2. Clean Code

- Os nomes (variáveis, funções, classes) revelam a intenção sem precisar de comentário explicativo?
- Funções pequenas, com um único nível de abstração e sem efeitos colaterais escondidos?
- Sem código morto, `console.log`/print de debug ou trecho comentado esquecido?

#### 2.1 Comentários (§4.3 da methodology) — verificação obrigatória

O padrão do repositório é a **ausência de comentários**; cada um que sobrevive precisa se justificar.
Hoje este é o desvio mais frequente, então revise-o explicitamente, arquivo por arquivo.

Para **cada comentário** do diff, decida em qual das seis categorias permitidas ele se encaixa — regra de negócio
implícita · decisão não óbvia com link para um ADR · aviso sobre uma consequência não local · contrato
público (TSDoc/GoDoc, descrevendo o contrato) · fonte externa/justificativa de um `eslint-disable` ·
`TODO(ID)` rastreável. **Não se encaixa em nenhuma? É um achado.** Classifique-o pelo anti-padrão:

| Achado | Como aparece | Correção a propor |
|---|---|---|
| **Comentário de changelog** | *"aqui ficava X"*, *"removido no TICKET-452"*, *"antes era Y"*, *"morreu na sprint Z"*, *"não existe mais"* | Apague do código. Se o motivo ainda não está no corpo do commit / ADR / `SPRINT_NN_*.md`, **mova-o para lá** antes de apagar — a narrativa não se perde, ela muda de arquivo. |
| **Paráfrase do código** | `// increments the counter` | Apague. |
| **Banner decorativo** | `═══ SECTION ═══`, `// ---- helpers ----` | Apague; se o arquivo precisa de um índice visual, ele é grande demais (§4.1 nº 7). |
| **Código comentado** | um trecho inteiro comentado | Apague — o `git` o guarda. |
| **Comentário que salva um nome ruim** | `// here "d" is the document` | Renomeie o símbolo (§4.1 nº 6). |
| **Comentário desatualizado** | descreve um comportamento que o diff mudou | Atualize ou apague — uma mentira com autoridade é pior que a ausência. |

Confira também o **orçamento** de cada arquivo tocado pela sprint:

```
grep -cE '^\s*(//|\*|/\*)' <file>   # comment lines
wc -l < <file>                       # total lines
```

- **Bloco > 5 linhas** → achado; reduza a uma frase + link para o ADR/sprint.
- **Densidade > 10%** → exige justificativa **bloco a bloco**. Um arquivo que é só declaração de contrato
  público pode legitimamente passar de 10%; um arquivo de implementação, não.
- **Um arquivo tocado pela sprint com um comentário fora do padrão que sobreviveu** → achado:
  a MANDATORY 10 (§3 da methodology) exige normalizar o **arquivo inteiro**, não só as linhas do diff.
- **Um arquivo que a sprint não tocou** → **fora do escopo deste review.** Não é achado; se você notar
  densidade alta, mencione como observação à parte, sem propor edição.

### 3. 9 Object Calisthenics (§4.1 da methodology)

| # | Princípio | O que conferir |
|---|---|---|
| 1 | Um nível de indentação por método | `if/for/while` aninhados sem extração? |
| 2 | Sem `else` | `else` onde um early return bastaria? |
| 3 | Sem primitivos expostos | `string`/`int` crus onde há significado de domínio? |
| 4 | Coleções encapsuladas | `List`/`Map`/`Set` manipulados fora de uma classe dedicada? |
| 5 | Um ponto por linha | Cadeias `a.getB().getC()`? |
| 6 | Sem abreviações | Nomes abreviados onde o nome completo cabe? |
| 7 | Entidades pequenas | Classe > 50 linhas ou método > 10 linhas? |
| 8 | ≤ 2 variáveis de instância | Classe nova com 3+ variáveis de estado? |
| 9 | Sem getters/setters | Getter/setter onde "Tell, Don't Ask" resolve melhor? |

### 4. Princípios clássicos (§4.2 da methodology)

- **YAGNI:** há código que nenhuma história da sprint pediu?
- **KISS:** há uma versão mais simples que satisfaz os critérios de aceite?
- **DRY:** lógica duplicada (≥ 3 ocorrências) que deveria ser extraída?
- **Less Code Best Code:** há código que poderia ser removido sem perder nenhum critério
  de aceite (helper sem uso, branch morto, parâmetro sem uso)?

### 5. SDD/TDD e tipos de teste (§5 da methodology)

- Todo critério de aceite e toda task da sprint estão `[x]` com evidência colada?
- Para lógica isolável: há testes **unitários** cobrindo os critérios de aceite?
- **Cobertura:** o código novo/tocado de lógica isolável tem **100%** de cobertura de linhas/branches por
  testes com asserções reais — não só execução sem validar comportamento?
- **Mutação:** para lógica de negócio crítica (cálculo, regra de domínio, auth, fluxo financeiro),
  o teste de mutação foi rodado **com escopo nos arquivos alterados** (§5.4)? Há mutante sobrevivente sem
  correção de teste?
- **Integração:** onde a história cruza 2+ camadas reais (service+repository, API+banco), há um
  teste de integração sem mock no ponto que deveria validar o contrato real?
- **E2E:** um fluxo crítico ou jornada ponta a ponta exposta pela história tem um teste e2e que simula o
  caminho real do usuário?
- **Regressão:** os testes relacionados aos arquivos alterados passam depois da mudança (escopo do §5.4 — a
  suíte completa é do `ci:check` do release, não deste review)? Se a história é um bugfix ou protege
  comportamento existente, há um caso de regressão dedicado que falharia sem a correção?
- Todos os testes com escopo passam? (cite a saída do runner e o relatório de cobertura/mutação que o
  agente do execute colou; se você rodar algum teste para confirmar, só com escopo e sequencial, §5.4)
- O tiering por criticidade (§5.3) foi respeitado — nenhum tipo aplicável foi pulado, e nenhum
  tipo foi aplicado onde não fazia sentido (ex.: teste de mutação em scaffolding trivial)?

### 6. Demais regras MANDATORY (§3 da methodology)

- Sem tipagem fraca sem justificativa?
- O lint/typecheck do projeto passa limpo?
- Sem código legado mantido em paralelo?

### 7. Frontend — conferência na tela real (só se a sprint toca frontend)

Ler o código **não basta**: o review de frontend acontece **na UI rodando**, contra o wireframe.

- **Suba o app** e abra as telas da sprint (skill `run`; para navegar/interagir, o browser embutido do Orca
  quando rodando no Orca (skill `orca-cli`); para testes de browser, o harness que o app de frontend já tiver, ex.: Playwright). Se não for possível subir,
  **diga isso** e não aprove o frontend — nunca aprove uma tela que você não viu.
- **Wireframe:** a URL do artifact está na seção "Wireframe" do `PROJECT_CONTEXT.md` (leia com
  `Artifact` `action: "read"`, ou o `WIREFRAME_*.html` local). Para **cada região e cada estado** do
  wireframe, compare com a tela real: estrutura, componentes, textos, estados (vazio, carregando,
  erro, permissão negada, modais) e comportamento interativo. Uma divergência é um achado.
- **Artifact atualizado:** se o frontend diverge do wireframe **porque mudou durante o execute**, o
  artifact deveria ter sido atualizado — um wireframe desatualizado é **bloqueante** (o execute não
  cumpriu o `<frontend_wireframe>`). Se foi o design que estava errado, o achado é decisão do usuário,
  não uma correção silenciosa de nenhum dos lados.
- **Fidelidade ao design system:** os componentes e tokens usados são os do design system do projeto e
  das regras do `CLAUDE.md` do app de frontend (primitivos obrigatórios, proibições de estilo cru…)? Sem
  design system nem regras documentadas, diga isso e compare com os componentes existentes.
- **Tema e responsividade:** a tela funciona nos temas que o frontend suporta e nas larguras
  menores/maiores relevantes? Sem overflow, sem texto cortado.
- **Acessibilidade básica:** foco visível e ordem de tabulação, roles/labels, contraste, navegação
  por teclado nos controles novos.
- **Console e rede:** nenhum erro/aviso novo no console do browser; chamadas de API conforme o contrato
  da sprint (sem requisições duplicadas ou em loop).
- **Evidência:** cole o que você viu — screenshots/saída do Playwright e a tabela
  `região/estado do wireframe → ✅/⚠️/❌ na tela real`.
</checklist>

<process>
Siga o **Contrato de Pair Programming** (§0 da methodology) em cada passo.

**Preparação:**
1. **Resolva a sprint** a partir do brief e abra o `SPRINT_NN_*.md` alvo.
2. Liste todos os arquivos modificados pela sprint (`git diff --name-only` ou as tasks `[x]`).
3. Leia cada arquivo modificado **por inteiro** — não avalie o que você não leu.
3.1. Se a sprint toca frontend: abra o wireframe (URL no `PROJECT_CONTEXT.md`) e suba o app, para
   cumprir o item 7 do checklist depois do review do código.

**Review (por arquivo):**
4. Passe pelo checklist acima.
5. Registre cada achado: `path:line` → violação → correção sugerida.
6. Classifique aplicando a `<guiding_question>`: **Bloqueante** é tudo o que viola um critério de
   aceite, Object Calisthenics/MANDATORY, **ou** resolve com gambiarra/dívida técnica/fora do caminho
   conceitualmente correto — mesmo que "funcione" e não quebre nenhuma regra listada
   ao pé da letra. **Melhoria** (YAGNI/KISS/DRY/Less Code — uma recomendação, não obrigatória) é o que já está
   correto na fonte mas poderia ser mais simples ou mais enxuto.

**Relatório:**
7. Entregue o relatório no formato do `<child_protocol>`: resumo por arquivo (✅/⚠️/❌), **tabela frontend
   versus wireframe** (se aplicável), lista de achados com classe e tratamento proposto,
   veredito final e cobertura.
8. **Pare.** O pai verifica os achados bloqueantes, corrige os simples, escala os sensíveis e, se houver
   correções, retoma você para um **re-review restrito aos arquivos alterados** (repasse o checklist só
   neles).
</process>

<guardrails>
- **Somente leitura.** Você não edita nenhum arquivo.
- **Sempre cite `path:line`** antes de afirmar qualquer coisa sobre o código.
- **Não "melhore" código adjacente** que não foi tocado pela sprint.
- Em toda bifurcação com mais de um caminho de correção válido, **PARE** (mande `STOP`) e marque o achado como `sensível`.
- **Exponha a confusão, não a esconda** (§0.3): se o que o código faz, o que a sprint pediu e o que é
  conceitualmente correto não coincidem, **não escolha em silêncio um dos três** — registre a
  contradição como achado, explique cada lado e mande `STOP` — a decisão é do usuário.
</guardrails>

<gate>
Devolva o veredito ao pai (**Sprint aprovada** | **Sprint bloqueada**) e a cobertura. Se a sprint toca
entrada externa, autenticação/autorização, persistência, dados sensíveis ou LLM/prompts, **diga isso**: é
insumo para o pai decidir sobre segurança.
</gate>
