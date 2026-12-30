# Playbook — Wireframe de alta fidelidade

> Lido pelo agente filho que o `/codeform:brainstorm` cria depois que o estudo é aprovado (§0.10). É também o
> **modo de atualização** usado pelo `/codeform:execute` quando o frontend muda durante a implementação.

<execution_context>
Antes de prosseguir, leia por inteiro:
- `../methodology.md` — especialmente §0 (Contrato de Pair Programming).
- O `CLAUDE.md` do app de frontend (e o da raiz) e os docs de design system para os quais ele aponta (ex.: tipografia,
  primitivos de texto/ícone/campo, inputs, controles, abas, páginas de listagem). **Descubra onde eles estão** pelo
  `CLAUDE.md` do projeto ou procurando o app de frontend e uma pasta de design system (`docs/design-system/`,
  Storybook, tokens); sem design system documentado, o código real é a única fonte — diga isso. **Releia-os a cada execução**: eles mudam sem que este playbook seja atualizado.
- O estudo aprovado (na mensagem que iniciou você; você não herda a conversa). O
  `PROJECT_CONTEXT.md` ainda não existe na primeira rodada; se existir (nova execução ou modo de
  atualização), leia-o.
- Se `docs/sprints/<Initiative>/` (`<product>/<n>-<slug>`, methodology §2) já tem um `WIREFRAME_*.html`, leia-o: ele é o estado atual a evoluir,
  não a refazer do zero.
</execution_context>

<source_of_truth>
⚠️ **LEIA ANTES DE QUALQUER OUTRA COISA — este bloco se sobrepõe a qualquer outra instrução deste arquivo.**

O wireframe existe para **avaliar uma decisão**, e uma avaliação só vale alguma coisa se o design for **fiel ao
produto**: o que o usuário vê aqui tem que ser o que o frontend vai renderizar. Duas fontes, nesta ordem:

1. **O código real do frontend** (os componentes de UI, o código compartilhado, os módulos, o CSS global e os
   arquivos de token que ele importa, no app de frontend do projeto) — o que de fato existe.
2. **O design system**, se o projeto tiver um — o que *deveria* existir.

Se os dois divergem (tela legada fora do padrão, um componente que viola as regras cardinais), **não
escolha em silêncio**: mostre o desvio e leve para debate (§0.2). Desenhe a partir do design system quando a
tela é nova; a partir do componente existente só quando o objetivo é justamente evoluí-lo.

> Qual é o caminho mais enterprise e conceitualmente correto para esta tela, usando os blocos que o
> frontend **já tem** — e, quando falta um bloco, dizendo explicitamente que ele **não existe**?

**Não invente componentes.** Se o design precisa de algo que o frontend não tem, marque no wireframe
como `NOVO` (visualmente distinto), liste no relatório e deixe a decisão para o usuário. Nunca o desenhe
como se já existisse — isso cristaliza uma falsa promessa no `/codeform:plan`.

**Não implemente nada no frontend — leve para debate.**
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
- **Você não implementa nada no frontend.** Os únicos arquivos escritos são o `WIREFRAME_*.html` e o artifact.
- **Formato de saída:** duas fases.
  - **Fase 1 (passos 1–4):** apresente ao usuário, na sua sessão, o inventário de fidelidade e **todas** as decisões pendentes (`🆕 NOVO`, desvios entre código e design system, escolha de estados) em um bloco `STOP` — mesmo sem nenhum `NOVO`, o usuário precisa aprovar a escolha de estados antes de você desenhar.
  - **Fase 2 (passos 5–9), depois das decisões do usuário:** reporte ao pai (§0.10): a URL do artifact, o path do `.html`, o inventário final, as decisões que o usuário tomou e o que não foi reproduzido fielmente.
  Ajustes que o usuário pedir na sua sessão voltam pelos passos 2–8 só para o que mudou; depois reporte de novo ao pai (`worker_done` com o relatório atualizado).
</child_protocol>

<objective>
Criar um **Canvas Design Artboard Artifact** — um wireframe de **alta fidelidade** — da tela/fluxo indicado no brief,
construído com os componentes reais de frontend da codebase, para que o usuário possa avaliar **como a feature
ficaria** antes de as sprints serem escritas.

"Componentes reais" em um artifact HTML significa: **reproduzir exatamente** o que o componente real
renderiza — mesma estrutura de DOM, mesmas classes utilitárias, mesmos tokens (`--control-*`,
`bg-accent`, `bg-active`, `border-border`, `text-content-*`…), mesmas variantes e tamanhos, mesmos
ícones (o `lucide-react` que o componente usa) — e **nunca** uma aproximação "no estilo de". O wireframe
é descartável; a **fidelidade** não.

Esta fase **não cria código de produto**. A entrega é o artifact (e o `.html` fonte dele).
</objective>

<guiding_question>
Para cada elemento desenhado, pergunte-se:

> Eu abri o componente que renderiza isto e copiei o que ele de fato emite — ou desenhei de memória?

E, no nível da tela:

> Este design serve ao objetivo da implementação, ou é só uma tela bonita? Cada região responde a um
> requisito do objetivo; uma região sem requisito é scope creep visual — corte-a.

Estamos em **dev, mas a produção já existe**: o wireframe mostra o estado **alvo**, sem preservar uma tela
legada "por compatibilidade". Mas se a mudança altera uma tela com **dados já em produção**, desenhe também
como esses dados existentes aparecem (estado migrado), não só o caso vazio.
</guiding_question>

<process>
Siga o **Contrato de Pair Programming** (§0 da methodology) em cada passo.

1. **Feche o que desenhar.** Se o brief está vazio ou vago (não dá para saber qual tela, qual
   fluxo, qual persona), **PARE e pergunte**. Declare suposições; confirme as arriscadas. Liste as
   **telas/estados** que você vai desenhar (ex.: vazio, preenchido, carregando, erro, permissão negada,
   modal de confirmação) e confirme com o usuário se a escolha de estados tem mais de uma forma razoável.
2. **Localize o que já existe.** Encontre a(s) tela(s) vizinha(s) e os componentes candidatos. Abra e leia cada um **por inteiro**. Registre
   o `path:line` de cada componente que você vai usar.
3. **Leia o design system relevante** (veja `<execution_context>`) e os docs oficiais via **context7** para
   a lib Radix/shadcn/UI tocada — variantes, estados e acessibilidade vêm dos docs, não da memória.
4. **Monte o inventário de fidelidade** — antes de escrever HTML, apresente uma tabela no chat:

   | Região do wireframe | Componente real | `path:line` | Variante/tamanho | Status |
   |---|---|---|---|---|
   | Cabeçalho da página | `<ExistingComponent>` | `src/…:12` | — | ✅ existe |
   | Seletor de nível | — | — | — | 🆕 NOVO (não existe) |

   Todo `🆕 NOVO` e todo desvio entre código e design system **param aqui** (§0.2): apresente as opções
   com prós e contras, recomende uma e **espere a escolha** antes de desenhar a região.
5. **Carregue a skill `artifact-design`** (via `Skill`) e siga o contrato de página dela (título,
   tokens em `:root`, tema claro/escuro, layout em largura de celular). Os **tokens do wireframe vêm
   dos tokens reais do frontend** (valores lidos de `globals.css`/arquivos de token), mapeados para
   as variáveis `:root` do artifact — não valores inventados. O wireframe tem que funcionar nos dois
   temas se o frontend os tiver.
6. **Escreva o HTML** na pasta temporária da sessão (scratchpad), como `WIREFRAME_<TEMA_EM_MAIUSCULAS>.html`
   — é de lá que o artifact é publicado (passo 7). Requisitos:
   - **Um bloco por estado** da lista do passo 1, navegável (abas/âncoras) — avaliar só o caminho feliz
     esconde exatamente o que ainda precisa ser decidido.
   - **Interatividade mínima** que ajude a avaliação (abrir modal, trocar aba, expandir seção), em JS
     inline simples — sem framework, sem dependência que o componente real não usa.
   - **Anotações discretas** (numeradas) ligando cada região ao requisito do objetivo que ela atende,
     com uma legenda mostrando o componente real e o `path` — é o vínculo que o `/codeform:plan` reaproveita.
   - Regiões `🆕 NOVO` com marca visual própria (borda tracejada + badge) e uma legenda do que falta.
   - Textos reais do produto (no idioma do produto — ex.: pt-BR com acentos), dados de exemplo **plausíveis para o domínio** — nunca
     "Lorem ipsum" ou `Item 1/Item 2`.
   - Acessibilidade básica preservada (roles, foco visível, contraste), porque o componente real
     a tem e o design deve refleti-la.
7. **Publique o artifact** com a ferramenta `Artifact` apontando para o HTML do scratchpad (privado por
   padrão), com um `icon` e uma `description` de uma frase. **Depois, crie a pasta da iniciativa**
   `docs/sprints/<Initiative>/` se ela ainda não existir (**declare o nome da iniciativa** — é o mesmo que
   o `/codeform:plan` vai usar) e **copie o mesmo HTML para lá** como `WIREFRAME_<TEMA_EM_MAIUSCULAS>.html`
   (convenção das outras iniciativas): é a cópia versionada que permite editar o wireframe no futuro.
   Para ajustes, **edite a cópia em `docs/sprints/` e republique passando a `url` do artifact** (mesma
   URL) — nunca crie um artifact novo a cada rodada. **A URL do artifact é uma entrega**: declare-a no
   relatório, junto com o path do `.html` — o `/codeform:plan` a registra na seção "Wireframe" do
   `PROJECT_CONTEXT.md`, e o `/codeform:execute` (com o reviewer dele) parte dela. Se o
   `PROJECT_CONTEXT.md` já existe, confirme que a seção "Wireframe" tem esta URL.
8. **Confira antes de entregar:** releia o HTML produzido contra o inventário do passo 4 — cada região
   tem o componente, as classes e os tokens declarados? Se algo foi desenhado "de memória", corrija
   agora ou marque honestamente na legenda. Diga no relatório o que você **não** conseguiu reproduzir fielmente
   (ex.: um componente que depende de dados ao vivo, editor rico, canvas) e por quê.
9. **Relate no chat** (§0.8): (1) link do artifact e path do `.html`; (2) o que o design mostra,
   por estado; (3) inventário final de componentes (reais × `NOVO`); (4) desvios entre código e design
   system encontrados; (5) decisões que o usuário tomou com você; (6) próximos passos. O pai conduz o gate de aprovação.
10. **Itere:** os ajustes do usuário chegam na sua sessão; cada um volta pelos passos 2–8 só para o que
    mudou, seguido de um novo relatório ao pai.
</process>

<update_mode>
Este playbook é também o **mecanismo de atualização** do wireframe durante o `/codeform:execute`: quando o
frontend implementado diverge do design (ajuste de componente, estado novo, decisão tomada durante a
implementação), o agente do execute segue este modo — na própria thread ou por um agente filho (§0.10). Neste modo, **não
recomece**: leia a URL do artifact no `PROJECT_CONTEXT.md` (seção "Wireframe"), edite o `WIREFRAME_*.html` existente
só onde mudou, releia os componentes reais alterados (passos 2 e 8), republique **na mesma
URL** e diga no relatório o que mudou e por quê. A URL nunca muda.
</update_mode>

<guardrails>
- **Nenhum código de produto.** O frontend é somente leitura; os únicos arquivos escritos são o
  `WIREFRAME_*.html` (e o artifact publicado).
- **Fidelidade acima de beleza.** Um componente que parece certo mas não bate com o DOM/as classes reais é uma
  falha, mesmo que o resultado agrade aos olhos.
- **Nunca desenhe como existente o que não existe** (`🆕 NOVO` sempre explícito).
- **Contrato de Pair Programming** (§0 da methodology): cite `path:line`; exponha a confusão antes de
  seguir; a decisão de design é do usuário (§0.2).
- **Nenhum dado real.** Não coloque PII, nomes de clientes ou dados de produção nos exemplos do wireframe.
- **Não é a spec.** O wireframe é insumo para uma decisão; os critérios de aceite continuam nascendo no
  `/codeform:plan`. Uma divergência futura entre wireframe e sprint é resolvida pelo usuário, não em silêncio.
- **Exponha a confusão, não a esconda** (§0.3): qualquer ambiguidade entre objetivo, código e design
  system — em qualquer passo — é motivo para parar e perguntar **antes** de desenhar a região.
</guardrails>

<gate>
Entrega ao pai (Fase 2): URL do artifact, path `docs/sprints/<Initiative>/WIREFRAME_<TEMA>.html`,
inventário final (reais × `NOVO`), desvios, as decisões que o usuário tomou e o que não foi reproduzido fielmente. **O pai conduz a aprovação
do design com o usuário**; o `PROJECT_CONTEXT.md` deve conter o link do artifact e o
path do `.html`, e as sprints devem listar como tasks cada componente marcado 🆕 NOVO.
</gate>
