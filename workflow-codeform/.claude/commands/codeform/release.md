---
name: codeform:release
description: "Libera a branch — valida as convenções que o projeto declara (commits, título do PR, branch como aviso) na thread principal, confere se as issues estão sincronizadas, roda o ci:check das unidades tocadas em agentes filhos mecânicos (passos sem testes um filho por unidade, em paralelo; suíte de testes completa uma unidade por vez, em sequência) e, se tudo ✅ e sem avisos, abre o PR. É o único ponto do ciclo em que a suíte de testes completa roda. Genérico: descobre as regras e a receita de CI no repositório atual."
argument-hint: "[--base <branch>] (branch de comparação; padrão: a base de trabalho que o projeto declara, ou a branch padrão do repositório)"
allowed-tools:
  - Read
  - Bash
  - Glob
  - Grep
  - Task
  - Agent
---

<execution_context>
Antes de prosseguir, leia `../../skills/codeform/methodology.md` por inteiro — especialmente §0 (Contrato de Pair
Programming), §0.7 (delegação) e §5.1.1 (documento de feature).

**Este comando não sabe nada do projeto de cor.** As regras e a receita de CI vêm do repositório atual,
lidas a cada execução:
- `CLAUDE.md` (raiz e serviços), `CONTRIBUTING.md` e os docs para os quais eles apontam — formato de commit e
  branch, tipos aceitos, regra do título do PR, método de merge, branch base de trabalho, regras de issue/board.
- **Rótulos legados:** em docs escritos antes desta versão, aceite também os rótulos em inglês mapeados na methodology §2.1 (rótulos, tiers, vereditos, badges, textos de issue); tudo que você escrever usa os rótulos em pt-BR.
- `.github/workflows/` (ou o CI que o projeto usar) — o workflow que **valida as convenções** (se houver) e a
  receita real de cada unidade (todos os passos), incluindo os workflows reutilizáveis que ele herda.
</execution_context>

<ci_rule>
⚠️ **Rode todo passo do workflow que pode reprovar o job, incluindo typecheck e extra_check, com o comando
exatamente como está no YAML. Cada um aparece no relatório.**

- Os passos saem do YAML lido agora (o workflow da unidade e o reutilizável, com cada input resolvido pelo
  override ou pelo default), inclusive instalação e preparação. Não há lista fixa de passos.
- Workflow sem filtro de path roda em todo PR: os passos dele também entram, na raiz do repositório e com
  filho próprio se não pertencerem a uma unidade. A validação de convenções é o Bloco A.
- Ficam de fora só os passos que não reprovam o job (`continue-on-error` verdadeiro, `if` falso) e os `uses:`, que
  preparam o ambiente do runner.
- As únicas diferenças permitidas no comando, ambas **declaradas no relatório**: o runner de testes em modo serial
  e a variante de lint que não altera arquivos.
</ci_rule>

<source_of_truth>
⚠️ **A fonte da verdade é o que o projeto declara e o CI que realmente roda, não a sua memória de outros
repositórios.**

Arquitetura não é julgada aqui: **a conformidade é auditada** contra um padrão que já existe. Dito isso:

- Se a prosa das convenções (`CLAUDE.md`/`CONTRIBUTING`) diverge do que o workflow de validação **realmente**
  confere, isso é um **achado** (deriva entre documentação e enforcement) — relate-o, não o resolva escolhendo em silêncio um dos
  dois.
- **Uma regra que o projeto não declara não é validada.** Sem regra de título do PR, sem regra de "uma unidade por
  commit" ou sem convenção de branch, o item correspondente é pulado **e o relatório diz que foi pulado e
  por quê**. Não importe regras de outro projeto.
- Não invente comandos. Se o CI da unidade não define um passo, use o padrão do workflow
  reutilizável que ele chama; se esse também não tiver o passo, **não rode nada no lugar** e diga isso no relatório.
- Repositório sem CI legível: descubra os comandos nos manifestos (`package.json`, `Makefile`, `go.mod`,
  `pyproject.toml`…), **declare a suposição** e peça confirmação antes de rodar.

**Não corrija nada por conta própria — relate e leve para debate** (§0.2 da methodology).
</source_of_truth>

<delegation>
⚠️ **Agentes filhos só para execução mecânica — nunca para julgar** (§0.7; como: §0.10 da methodology).

Todo filho aqui é **somente leitura** e o relatório dele é a **saída bruta**: exit code + log bruto (stdout+stderr) de cada comando.

Os passos do CI são **determinísticos**: exit code + log, sem ambiguidade a resolver.

- ✅ **Permitido:** você resolve os comandos reais de uma unidade (CI + reutilizável) e cria filhos com uma
  spec fechada: *"rode exatamente estes comandos, nesta ordem, no diretório `<unit_path>`, e retorne o
  exit code e o log bruto (stdout+stderr) de cada um — nada mais."* **Passos sem testes:** um filho por
  unidade tocada, em paralelo (use a variante de lint que não corrige — um filho nunca altera arquivos).
  **Testes:** um único filho roda a suíte completa de cada unidade, **uma unidade por vez**, pelo lock único de testes
  (§5.4: testes nunca em paralelo).
- ❌ **Proibido:** pedir ao filho que resuma o log, decida se a falha é grave, sugira uma correção ou
  interprete o resultado.

**Você lê o log bruto, decide o veredito e escreve o relatório.** Se um filho retornar qualquer coisa que
não seja exit code + log (ex.: "tudo passou"), trate como incompleto e leia o log antes de relatar.

A validação de convenções (Bloco A) e a **abertura do PR** (Bloco D) **nunca** são delegadas: são determinísticas,
cabem na thread principal, e a segunda é uma ação visível para outras pessoas.
</delegation>

<objective>
Validar que a branch atual está pronta e, se estiver, **abrir o PR** no repositório atual:

1. **Convenções** (Bloco A) — as que o projeto declara (commits, título do PR, "unidade por commit"…),
   replicando a lógica do workflow de validação, se existir; o nome da branch conta só como aviso.
2. **Issues** — critérios de aceite da pai e das sub-issues todos `[x]` e sub-issues fechadas; caso contrário, **o PR não é aberto** (passo 6).
3. **`ci:check`** (Bloco B) — para cada unidade que a branch tocou, a receita real de CI dela: todo passo da
   `<ci_rule>`, com a **suíte de testes completa**. É o **único** lugar do ciclo em que a suíte completa roda (methodology
   §5.4); no `execute`, no review e nas lanes, os testes são só com escopo.
4. **PR** (Bloco D) — só se tudo ✅ **e sem nenhum aviso**.

Até o Bloco D, este comando é **somente leitura**: relata o que está quebrado e espera a decisão do usuário antes de
qualquer correção.
</objective>

<when_to_apply>
**Sempre obrigatório**, para toda branch, antes de abrir ou atualizar um PR. É **por branch, não por
sprint**: roda uma vez, depois que **todas** as sprints da branch passaram pelo `/codeform:execute` (review e
segurança incluídos) — e, se houve paralelismo, depois do `/codeform:orchestrate --merge`.
</when_to_apply>

<scope>
O escopo é a **branch atual comparada com uma branch base** (`--base`).

1. **Commits no escopo:** `git log <base>..HEAD` — todo commit que a branch atual tem e a base não tem.
2. **Commits de merge são ignorados no Bloco A**: um commit com mais de um pai (ex.: sincronizar a base na branch)
   tem um diff que cruza unidades por natureza e não pode ser tratado como violação. Confirme no workflow de validação
   do projeto, se houver, que ele faz o mesmo.
3. **Unidades tocadas:** a união das unidades (serviço, pacote, app) que os arquivos dos commits no escopo
   tocam. O mapa `path → unidade` vem do projeto (workflow de validação, filtros de path dos workflows de CI
   ou `CLAUDE.md`); em um repositório de unidade única, é a raiz. Só as tocadas entram no Bloco B.
4. **Fora do escopo:** unidades que a branch não tocou não passam pelo `ci:check`. Algo quebrado visto de
   passagem em uma não tocada é uma observação, não uma ampliação de escopo.
</scope>

<process>
Siga o **Contrato de Pair Programming** (§0 da methodology) em cada passo.

### Preparação

0. **Pré-condições do release** — qualquer falha: **pare e diga o que falta**.
   - A branch atual **não** é uma branch protegida (methodology, "Branch base de trabalho") nem uma branch de lane (listada na seção "Lanes" do `SPRINTS_OVERVIEW.md`, se houver).
   - `git status --porcelain` **vazio** (há trabalho sem commit → o PR não representaria a branch).
   - Se a branch tem uma iniciativa — a pasta `docs/sprints/<Initiative>/` cujo `<n>` (o início do **último** segmento
     do path) é a issue da branch; outras pastas de iniciativa tocadas pela mesma branch **não** são conferidas: **toda** sprint do
     `SPRINTS_OVERVIEW.md` está concluída (`[x]`) **e** tem a seção "Registro dos gates" preenchida (review ou
     dispensa com motivo; segurança ou "não se aplica" com motivo; **riscos aceitos** listados). Uma sprint sem
     o registro = a execução não passou pelos gates: **bloqueie** e diga ao usuário para rodar `/codeform:execute`.

1. **Resolva a base:** `--base`; caso contrário, siga "Branch base de trabalho" na methodology. Confirme que ela existe:
   `git rev-parse --verify <base>`. Se não existir ou houver mais de uma candidata, **PARE e pergunte**.
2. **Leia as fontes reais** (frescas, não de memória): as regras de convenção do projeto (`CLAUDE.md`,
   `CONTRIBUTING`), o workflow de validação de convenções (tipos aceitos, mapa path→unidade, exceções como
   arquivos gerenciados) e, para cada unidade do passo 4, o workflow de CI + os reutilizáveis que ele herda.
3. **Reúna os commits no escopo:** `git log <base>..HEAD --format='%H %P'` (commits de merge pelo número de
   pais) e, para cada commit que não é de merge, `git show --name-only --format=`.
4. **Mapeie as unidades tocadas:** aplique o mapa `path → unidade` aos arquivos de todos os commits do passo 3,
   respeitando as exceções que o projeto declara (ex.: arquivos gerenciados por uma ferramenta de release).

---

### Bloco A — Convenções (nunca delegado)

Cada item abaixo se aplica só **se o projeto declara a regra** (passo 2). Sem regra: pule-o e registre isso.

5. **Nome da branch:** se o projeto declara um padrão, relate como **aviso** (nunca falha) o que não
   o segue.
6. **Issues concluídas** (só com uma issue de origem — o `<n>` da pasta da iniciativa, o início do último segmento de `docs/sprints/<Initiative>/`): siga "Localizar"
   no §2 da methodology e releia a pai e **todas** as sub-issues (`gh issue view <n> --json state,body`).
   **❌ Bloqueia o PR** se qualquer um destes for verdade: (a) a pai tem um critério de aceite `- [ ]`; (b) alguma
   sub-issue tem um critério `- [ ]`; (c) alguma sub-issue está aberta; (d) uma sub-issue não casou com nenhuma
   História (não há como provar que foi concluída). Liste número + o que falta. Não edite aqui (somente leitura):
   proponha rodar a sincronização do `/codeform:execute` §19b (ou, depois de um `--merge`, o passo 16 do
   `/codeform:orchestrate`). Um critério que o usuário decide não cumprir é decisão dele: ele atualiza a issue
   (ou autoriza explicitamente seguir); você nunca marca `[x]` para desbloquear o PR.
7. **Título do PR**, se o projeto declara uma regra e um PR já existe (`gh pr view --json title` — se falhar porque
   ainda não há PR, **pule e diga isso**): falha se violar a regra (ex.: exigir ou proibir o formato de conventional
   commit).
8. **Commits:** aplique **só** as regras de commit que o projeto declara — formato da mensagem e, se houver,
   "no máximo uma unidade por commit". Para a regra de unidade, colete por commit que não é de merge o conjunto de
   unidades que os arquivos dele tocam (passo 4, por commit, não a união); mais de 1 é violação — registre `sha`,
   as unidades e a mensagem. A regra é **por commit**, não por branch: uma branch multiunidade legítima, com
   um commit por unidade, está correta.

8a. **Documento de feature** (methodology §5.1.1, "Release"; só se o projeto declara um): confira cada sprint da
    iniciativa como a methodology diz; uma violação é **❌**, nunca aviso. Uma linha `Motion:` que cita um arquivo também exige que o arquivo exista e que a página
    o mostre. Somente leitura: proponha rodar `/documentation` para escrevê-lo.

---

### Bloco B — `ci:check` (delegação mecânica permitida)

9. Para cada unidade do passo 4: resolva a receita real (passo 2) e monte a lista exata de comandos (`<ci_rule>`),
   na ordem do CI daquele toolchain, separando os passos **sem testes** dos passos que **rodam testes** (inclusive um
   passo extra que os rode). O comando de teste é o
   do CI, **sem filtro de escopo** (a suíte completa da unidade), com o runner em modo serial (Jest:
   `--runInBand`; outro runner: o equivalente, conferido nos docs/`--help`). Se o CI já roda os testes em
   paralelo, a única diferença permitida é essa flag — **declare-a no relatório**.
10. **B1 — passos sem testes:** crie **um filho por unidade tocada, em paralelo** (`<delegation>`, §0.10; agent `ci-runner`; child-id
    `release-lint-<unit>`): spec com os comandos exatos e o `unit_path`, relatório exigido =
    exit code + log bruto de cada comando, nada mais.
    **B2 — testes (depois do B1):** **um único** filho (agent `ci-runner`; child-id `release-tests`) roda a suíte completa de cada
    unidade, **uma unidade por vez, na ordem do passo 4**, nunca duas ao mesmo tempo; mesmo retorno. Uma unidade
    cujo build falhou no B1 não entra no B2: marque o teste como `— (bloqueado)`. A falha de um passo não dispensa
    os outros; só o que depende dele (ex.: instalação) fica `— (bloqueado)`.
11. **Leia você mesmo o log bruto de cada filho** (o arquivo de relatório dele, §0.10) antes de classificar qualquer coisa como ✅/❌. Um exit
    code 0 sem log legível ainda precisa ser conferido — não confie só no número.

---

### Bloco C — Relatório

12. **Matriz de resultados:**

    Uma linha por passo de cada unidade (`<ci_rule>`):

    | Unidade | Passo | Comando | Resultado | Evidência |
    |---|---|---|---|---|
    | `<unit>` | `<nome do passo no YAML>` | `<comando rodado>` | ✅ / ❌ / — (bloqueado) | trecho do log |

    `—` significa "o CI desta unidade não tem este passo" (lint, teste ou build ausente, com o motivo) ou
    `— (bloqueado)`, nunca "eu não rodei". Relate exatamente a cobertura real do CI; nunca "complete" uma unidade
    com um passo que ela não tem.

13. **Violações e avisos** (Bloco A), no formato:
    ```
    ### ⚠️ <aviso>: <detalhe>
    **Esperado:** <regra declarada pelo projeto, com a fonte>
    ```
    ```
    ### ❌ Commit <sha> viola <regra>: <detalhe>
    **Mensagem:** <primeira linha do commit>
    **Correção recomendada:** <o que a regra pede>
    ```

---

### Bloco D — Veredito, decisão e PR

14. **Veredito:** ✅ **Pronta para PR** (pré-condições, Bloco A sem violações **e sem avisos**, `ci:check`
    (Bloco B) todo ✅ ou `—` por passo inexistente) | ⛔ **Bloqueada** (qualquer ❌) | ⚠️ **Com avisos** (nenhum ❌, mas há avisos — ex.: branch
    fora da convenção). Uma issue pendente (passo 6) é ❌, não aviso.
15. **⛔ ou ⚠️ — pare.** Relate e **espere a decisão** (§0.2). Se uma violação tem mais de uma forma válida
    de corrigir, **PARE**, apresente as opções e espere a escolha. **Não abra PR.** Correção
    aprovada: cirúrgica, com o diff, rodando **só a verificação afetada** e colando a saída; depois confirme que
    o item virou ✅ sem reabrir os que já estavam ✅. Mexer no histórico (`git rebase`) é uma operação
    destrutiva — só com aprovação explícita.
16. **✅ — abra o PR você mesmo:**
    a. **Faça push da branch de trabalho:** `git push -u origin HEAD`. **Nunca** a branch padrão nem a base,
       nunca `--force`.
    b. **Já existe um PR para a branch?** (`gh pr view`). Se existe: o push já o atualizou — relate a URL e
       pare; **não** crie outro.
    c. **Título:** siga a regra de título do PR que o projeto declara (formato, se deve ou não ser
       conventional) e **valide-o contra essa regra** antes de criar. Sem regra: um título curto que descreva o
       objetivo.
    d. **Template:** se `.github/pull_request_template.md` (ou equivalente) existe, use-o como estrutura do
       corpo. Sem template, o corpo, no idioma do repositório, tem: (i) **Resumo** — o objetivo (§2 do
       `PROJECT_CONTEXT`); (ii) **Sprints** — o que cada uma entregou; (iii) **Verificação** — a matriz do Bloco C;
       (iv) **Riscos aceitos** — o que o usuário aceitou nas seções "Registro dos gates" (severidade +
       justificativa), ou "nenhum"; (v) o método de merge que o projeto exige, se declarado. Termine com a
       linha de atribuição de PR da sessão. Não escreva um `@name` solto no corpo (ele notifica a pessoa).
    e. `gh pr create --base <base> --title "<title>" --body "<body>"` e relate a **URL**.
    f. **Comentário de validações na issue pai** (só com uma issue de origem; methodology §2, "Entregue, prove"):
       `gh issue comment <n> -F <file>` com todas as validações do release — para cada critério de aceite da
       pai, o teste que o cobre (nome + arquivo) e o resultado dele no `ci:check` (Bloco B); a matriz do Bloco C;
       a URL do PR; e o total de paradas para o usuário (soma das seções "Decisões e fontes" das
       sprints).
    g. **Card no board → `In review`** (só com uma issue de origem e só se o projeto declara um board com campo `Status`; sem
       um dos dois, pule e diga isso). Só a issue pai fica no board. Descubra os ids na hora, pelo nome, nunca de memória:
       `gh project field-list <n-do-board> --owner <org> --format json` (id do campo `Status` e da opção `In review`) e o item da
       issue pelo GraphQL descrito no `CLAUDE.md` ("Issues and Board"). Aplique com `gh project item-edit`, releia o
       `fieldValues` do item e relate o valor realmente salvo. Item vazio ou opção `In review` inexistente: não invente,
       relate e siga — o PR já está aberto.
</process>

<guardrails>
- **Somente leitura até o Bloco D.** Nenhuma edição, nenhum `git rebase`, nenhum commit reescrito sem aprovação
  explícita.
- **PR só com issues concluídas** (pai e sub-issues com critérios `[x]`, sub-issues fechadas) **e** ✅ com zero avisos. Um aviso ou falha = pare e pergunte. A autorização para abrir o PR vale
  só para esse caso verde.
- **Push só da branch de trabalho**, nunca da branch padrão/base, nunca com `--force`.
- **Nunca rode o `ci:check` de uma unidade fora do escopo** (passo 4).
- **Testes do `ci:check` nunca em paralelo** (passo 10, B2): uma unidade por vez, runner em modo serial.
- **Nunca invente cobertura nem regras:** passo de CI inexistente → `—` com o motivo; regra não declarada pelo
  projeto → item pulado e declarado no relatório.
- **A regra de unidade é por commit, não por branch** (passo 8) — não bloqueie uma branch multiunidade
  legítima.
- **Uma sprint sem "Registro dos gates" bloqueia** (passo 0): a execução não passou pelos gates de qualidade.
- **Exponha a confusão, não a esconda** (§0.3): se a documentação e o workflow de validação divergem, ou se
  uma unidade não tem receita clara, registre como achado e pergunte.
</guardrails>

<gate>
PR aberto: "Release concluído. PR: <URL> (base `<base>`)." Acrescente o método de merge que o projeto exige,
se declarado.

Se ⛔ **Bloqueada**: "Release bloqueado. Resolva os itens do relatório — um `ci:check` quebrado ou uma issue
com critério pendente/sub-issue aberta impede o PR."

Se ⚠️ **Com avisos**: "Release com avisos — o PR não foi aberto. Decida: corrigir os avisos ou me autorizar a
abrir o PR como está."
</gate>
