# docs

<small class="doc-updated">Última atualização: 2026-12-21</small>

## Onde registrar

| É… | Vai para |
|---|---|
| O desenho, os ADRs e as sprints de uma iniciativa | `sprints/<produto>/<n>-<nome-curto>/` |
| Um documento que explica uma feature (a função dela hoje no sistema) | `features/<produto>/<conceito>/README.md` |
| Uma decisão de engenharia já tomada, que vale além de uma iniciativa | `engenharia/decisoes/` |
| Uma decisão já tomada sobre o design system (token, escala, regra de componente) | `design-system/decisions/` (`NNNN-descricao.md`) |
| Ambiente local, testes, deploy, QA, performance ou a metodologia do time | `engenharia/<assunto>/` (`ambientes`, `qa`, `metodologia`, `deploy`, `performance`) |
| Convenção de issue, branch, commit ou nome de iniciativa | `engenharia/conventions/` (`issues.md`, `branchs.md`, `commits.md`, `iniciativas.md`) |
| Regra de engenharia que vale para o repositório inteiro (commits, issues, release, build) | `engenharia/<assunto>.md` |
| Um modelo para criar qualquer um dos documentos acima | `templates/` |
| Uma decisão que ainda não foi tomada | uma **issue** do GitHub |
| Um procedimento operacional | `runbooks/` (não é publicado no site) |
| Uma explicação curta de um conceito do time (o que é, por que existe, como se relaciona) | `conceitos/` |
| A lição em HTML ou em vídeo de um conceito, gerada pelas skills `lesson` e `video-lesson` | `lessons/<nome-curto>/` |
| Material de implantação no cartório, incluindo modelos de documento | `implantacao-cartorio/` |
| Design system | `design-system/` |
| Material comercial | `comercial/` |
| A visão 360 do sistema (regras de negócio e tecnologia), gerada por `/mentor:visao-360` | `visao-geral/` |
| O programa do site de documentação | `site/` |

## Padrão de nomes

A regra vale para nomes **novos**. Nomes antigos fora do padrão só mudam em tarefa própria, porque renomear quebra links.

| Onde | Padrão | Exemplo |
|---|---|---|
| Pasta | minúsculas, kebab-case | `design-system`, `implantacao-cartorio` |
| Pasta de iniciativa em `sprints/` | `<produto>/<n>-<nome-curto>`, minúsculas, kebab-case | `lumia-chat/722-model-cost-awareness` |
| Arquivo fora de `sprints/` | minúsculas, kebab-case | `execucao-de-testes.md` |
| Arquivo de registro numerado | `NNNN-descricao.md` | `0001-a-coleta-de-orfaos-do-storage-vai-para-o-shared.md` |
| Arquivo dentro de uma iniciativa | MAIÚSCULAS, snake_case | `PROJECT_CONTEXT.md`, `SPRINT_01_…md`, `ADR_01_…md`, `ESTUDO_01_…md` |

- **Sem acento, sem espaço, sem ponto** além da extensão, e sem prefixo `01. `. Acento em caminho quebra glob de
  shell, URL e a normalização Unicode do git entre sistemas operacionais.
- **`<n>`** é o número da issue de origem, sem zero à esquerda. O nome curto pode levar o domínio, mas não é obrigatório.
- **Pastas antigas de iniciativa** seguem Title-Kebab (`Lumia-Form-PDF-The-Template-Is-A-Document`) e não são
  renomeadas. A regra nova vale só para as novas.
- **Idioma:** português. Dentro de uma pasta que já tem idioma próprio (por exemplo `engenharia/decisoes/`, em
  inglês), siga a pasta.
- **Texto e nome:** em prosa, **Codeform**; em nome de arquivo ou pasta, `codeform`.
- `README.md` fica sempre com esse nome.

## Data da última atualização

Todo documento de `docs/` tem, logo abaixo do título, a linha `<small class="doc-updated">Última atualização: AAAA-MM-DD</small>`. Quem edita o conteúdo troca a data na mesma entrega. Os modelos de `templates/` já trazem a linha. Documentos de sprint escritos antes desta regra não são reescritos para ganhá-la.

## Issue, branch e pasta

O número da issue liga as três coisas.

| Item | Regra |
|---|---|
| Título da issue | `[PREFIXO] frase em português`. O tipo (`bug`, `enhancement`, `task`) fica só na label |
| Branch | `<tipo>/<n>-<nome-curto>` |
| Pasta da iniciativa | `docs/sprints/<produto>/<n>-<nome-curto>/` |

| Prefixo | Produto | Pasta em `sprints/` e em `features/` |
|---|---|---|
| `[LW]` | Lumia Work | `lumia-work/` |
| `[LC]` | Lumia Chat | `lumia-chat/` |
| `[LD]` | Lumia Docs | `lumia-docs/` |
| `[PLT]` | Plataforma (o que cruza os produtos: infra, segurança, contratos comuns) | `platform/` |
| `[BILL]` | Cobrança | `billing/` |

Toda issue tem prefixo. Quando o produto não é claro, quem cria a issue (inclusive o Claude) pergunta ao dono do
produto e traz um prefixo recomendado, com o motivo.

A iniciativa fica direto na pasta do produto, sem subpastas por serviço ou módulo. Observabilidade tem pasta própria,
ao lado dos produtos: `observability/`.

Exemplo (issue #722): título `[LC] …` · branch `feat/722-model-cost-awareness` ·
pasta `docs/sprints/lumia-chat/722-model-cost-awareness/`.

Prefixo novo só com decisão de quem coordena o produto.

## `sprints/_legacy/`

Guarda iniciativas antigas que ninguém mais consulta no dia a dia. Uma iniciativa só entra lá depois que **o dono da
área aprova**; ela é movida com `git mv`, sem renomear, para `_legacy/<produto>/`, e deixa de ser citada como referência. As iniciativas em
andamento ficam fora de `_legacy/`.

## Documento de feature

Cada conceito de um produto tem uma pasta `features/<produto>/<conceito>/` com um `README.md` que a explica, e outros arquivos na pasta quando o assunto pedir.
Quem cria a feature cria o documento; quem altera ou corrige atualiza o documento, inclusive a data de última atualização.
O checklist do PR cobra isso. O modelo está em `templates/FEATURE.md`.

## Site de documentação

O programa em `site/` monta um único site (Starlight, pt-BR) para ler a documentação no navegador, só em uso local.
Publica `engenharia/`, `features/`, `conceitos/`, `design-system/` e `visao-geral/`. Ficam de fora `runbooks/`, `sprints/`,
`comercial/`, `implantacao-cartorio/` e `templates/`; um link para um deles vira só o texto.

Para abrir o site:

```bash
cd docs/site
nvm use          # Node 24; o Astro recusa Node abaixo de 22.23.4
npm install      # só na primeira vez
npm run dev
```

A busca só existe depois do build: use `npm run build && npm run preview`.

Pasta nova em `docs/` só entra no site se for acrescentada à lista `published` de `docs/site/scripts/sync-docs.mjs`.

Como cada link aparece no site (regra em `docs/site/scripts/links.mjs`, testada por `npm test`):

- link para outra página publicada, ou para uma pasta publicada com `README.md`, vira link do site;
- imagem e outros arquivos publicados vão para `/assets/`;
- link para `sprints/` e `templates/` aparece só como texto (o `.md` continua funcionando no GitHub);
- link para código (fora de `docs/`) abre o GitHub, na branch `development`; uma definição de referência (`[rótulo]: href`) para `sprints/` também vira URL do GitHub, porque não pode virar só texto;
- o mesmo vale para `href` em HTML e em componentes MDX (caminho relativo para o `.md`, entre aspas duplas ou simples, como `href="…"`, `href='…'` ou `HREF = "…"`), que segue a regra da definição de referência; `href` com expressão (`href={…}`) não é lido;
- link interno sem destino, caminho absoluto, caminho que sai do repositório ou pasta sem `README.md` faz `npm run sync` falhar, mostrando `arquivo:linha`; `dev` e `build` nem começam. Corrija o link no `.md` de origem.

O menu fica em `docs/site/astro.config.mjs`, em ordem de leitura: cada grupo de topo vira uma aba no cabeçalho (`docs/site/src/components/Header.astro`) e o menu lateral mostra só a aba da página atual (`docs/site/src/routeData.ts`). Arquivo novo numa pasta já listada lá aparece sozinho (os numerados seguem a ordem do número). Pasta nova, ou arquivo novo na raiz de `design-system/`, só aparece no menu depois de ser acrescentado ao `astro.config.mjs`; a página continua acessível por link e pela busca. A página inicial `/` vem de `docs/site/home.mdx` (hero com o painel "Atalhos rápidos", "Por onde começar" e os cards de "Explore a documentação"; os `href` seguem a mesma validação do sync) e a página 404 vem de `docs/site/404.md`, com a mascote em `docs/site/src/assets/`. Os grupos do menu lateral abrem e fecham, e só o da página atual vem aberto.

Cada página mostra a trilha do menu acima do título (cada nome leva à primeira página do grupo) e o botão "Copiar página", que copia o Markdown da própria página (`docs/site/src/components/PageTitle.astro`). O ícone do GitHub no topo vem de `social` em `docs/site/astro.config.mjs`.

A navegação entre páginas não recarrega o site: o `ClientRouter` do Astro (`docs/site/src/components/Head.astro`) troca só o conteúdo e mantém o cabeçalho com a busca e o tema (`transition:persist` em `Header.astro`); as animações estão em `docs/site/src/styles/lumia-transitions.css` e somem para quem pede menos movimento. Um script novo que precise rodar em toda página deve escutar `astro:page-load` ou usar um ouvinte de clique no `document`, porque scripts de módulo rodam uma vez só.

As cores vêm de `apps/lumia-frontend/src/core/theme/`: o sync as copia para `docs/site/src/styles/lumia/` (ignorada pelo git) e `docs/site/src/styles/lumia-theme.css` só mapeia as variáveis do Starlight para esses tokens, sem valor de cor próprio. Se esses arquivos mudarem de lugar, o sync falha com o caminho que falta. A fonte Inter é baixada do Google Fonts no build (precisa de internet na primeira vez; depois fica em cache) e servida pelo próprio site; o corpo e os títulos usam a escala de leitura do design system (`docs/design-system/decisions/0001-escala-tipografica.md`).

O conteúdo de `docs/documentacao-lumia` (trabalho de outra pessoa) ainda não está no repositório. Quando entrar, vira uma seção nova do site.
