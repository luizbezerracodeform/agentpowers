# Padronização do frontend Next.js

<small class="doc-updated">Última atualização: 2026-12-10</small>

Vale para `apps/lumia-frontend`, o app principal. Os outros dois apps (`lumia-auth` e `lumia-landing-page`) também
são Next.js, mas têm estrutura própria e só seguem as seções de idiomas, variáveis de runtime e design system.

O código manda: este documento descreve o que o `lumia-frontend` já faz. O que é específico de um módulo
(Work, service-desk, import wizard...) está no `apps/lumia-frontend/CLAUDE.md`.

Stack: Next.js 16 (App Router), React 19, TypeScript, Tailwind CSS v4, shadcn/ui com Radix, TanStack Query 5,
Zustand, Zod 4. Testes com Jest e Testing Library (unidade) e Playwright (e2e).

## Idiomas

| O quê | Idioma |
|---|---|
| Código (variáveis, funções, arquivos, schemas) | inglês |
| Texto de tela, mensagem de erro e mensagem de validação | português (pt-BR) |
| Logs | português |
| Comentários | poucos; ver "Comentários" |

## Estrutura

```plaintext
src/
├── app/            roteamento: page.tsx e layout.tsx finos, que montam uma view de um módulo
├── modules/        uma pasta por feature, autocontida
├── core/           primitivas neutras de plataforma: http, query, forms, theme, upload
├── shared/         código compartilhado entre módulos, sem regra de negócio de uma feature
├── components/ui/  componentes base (shadcn)
├── hooks/  lib/    utilitários gerais
└── config/
```

`page.tsx` não tem regra de negócio nem `fetch`: ele só importa a view do módulo. Rota nova entra em `app/`, mas
a tela vive em `modules/<modulo>/presentation/views/`.

### Dentro de um módulo

```plaintext
modules/<modulo>/
├── index.ts               o que o módulo publica para fora
├── domain/                (só quando há regra pura: entidades, tipos de negócio)
├── application/           schemas Zod (`schemas/`), catálogos e funções puras de regra
├── infrastructure/        acesso ao mundo: `api/*.http-service.ts`, eventos, telemetria, preferências
├── presentation/
│   ├── views/             telas (`*.view.tsx`)
│   ├── viewmodels/        lógica de tela (`use-*.vm.ts`)
│   ├── components/        componentes (`*.component.tsx`)
│   ├── queries/           leitura e mutação de servidor (TanStack Query)
│   ├── stores/            estado local de UI (Zustand, `*.store.ts`)
│   └── hooks/ providers/ ...
└── __tests__/
```

Só as pastas de que o módulo precisa existem. Hoje `presentation` e `infrastructure` estão em quase todos os
módulos; `domain` existe em poucos. Não crie pasta vazia por simetria.

A dependência vai de `presentation` para `application`/`infrastructure`, nunca o contrário. `application` não
importa React nem `fetch`.

## Fluxo de dados

```plaintext
view  →  viewmodel (use-*.vm.ts)  →  [query/mutation]  →  http-service  →  backend
 UI       lógica de tela              cache e refetch      fetch + Zod
```

A query é o caminho para dado que se lê e se mantém em cache; o ViewModel pode chamar o `http-service`
direto quando a tela só dispara uma ação.

- **Dado do servidor** vive no TanStack Query (`presentation/queries/`). Não copie lista do servidor para um
  `useState` nem para uma store.
- **Estado só de tela** (filtro aberto, seleção, painel) vive em `useState` ou numa store Zustand.
- **Chamada HTTP** vive num `*.http-service.ts`, em `infrastructure/api/`, usando o cliente de `core/http`
  (`json-client.ts`: sessão por cookie e resposta validada por schema Zod; `parsed-json-client.ts`: o mesmo, com
  parser escrito à mão).
- **Caso de uso** (`*.usecase.ts`) existe, mas é raro: só quando há regra de aplicação que não cabe no
  ViewModel nem no schema.
- **Server Actions não são usadas.** A validação autoritativa é a do backend; o frontend valida para dar
  feedback.

## Zod

O schema é o contrato de dados do módulo e a fonte do tipo.

- Fica em `application/schemas/<nome>.schema.ts`, com mensagens em português.
- O tipo vem do schema (`z.infer`); não declare o tipo à mão em paralelo.
- O `http-service` valida a **resposta** com o schema; o formulário valida a **entrada** antes de enviar.
- Formulário com campos na tela usa `core/forms/submit-zod-form.helper.ts`: valida, mapeia os erros por campo,
  chama o service, mostra o toast e atualiza o estado.
- Nunca valide à mão (`if (email.includes('@'))`).
- O schema do `http-service` é o contrato do lado do frontend com o DTO do backend. Não há OpenAPI nem mock
  server versionados; quando o DTO muda, o schema muda junto.

## Módulos não se importam

Uma feature não importa o código interno de outra. O que duas features precisam em comum sobe para `core/` ou
`shared/`; copiar para dentro do módulo, ou importar do vizinho, são os dois erros. Antes de escrever uma
primitiva (cliente HTTP, helper de formulário, guard de navegação), procure em `core/` e `shared/`; a tabela
está no `CLAUDE.md` do app, em "Primitivos neutros". Cada fronteira importante tem um guard
(`*.grep.spec.ts`) que reprova o import indevido.

## Nomes de arquivos

| O quê | Padrão |
|---|---|
| Componente | `<nome>.component.tsx` |
| Tela | `<nome>.view.tsx` |
| ViewModel | `use-<nome>.vm.ts` |
| Hook | `use-<nome>.hook.ts` |
| Query ou mutation | `<nome>.queries.ts`, `use-<nome>.query.ts` |
| Store | `<nome>.store.ts` |
| Acesso HTTP | `<nome>.http-service.ts` |
| Schema Zod | `<nome>.schema.ts` |
| Provider, contexto | `<nome>.provider.tsx`, `<nome>.context.tsx` |
| Entidade, caso de uso | `<nome>.entity.ts`, `<acao>.usecase.ts` |
| Teste | `<nome>.spec.ts`, `<nome>.spec.tsx` (e `*.grep.spec.ts` para guards) |

Arquivos e pastas em kebab-case.

## Design system

A fonte da verdade visual está em [`docs/design-system/`](../../../design-system/). Consulte antes de inventar.
O `npm run lint:theme` reprova cor e tamanho cravados fora dos tokens. Regras que mais se erram:

- componente consome token de alias ou de componente, nunca a paleta crua;
- texto pela primitiva `<Text>` ou pelas classes `text-label/body/heading-*`, nunca `text-xs/sm/base`;
- ícone livre pela primitiva `<Icon>`;
- "rótulo + valor" por `<FieldRow>`.

## Variáveis de ambiente

Nunca use `NEXT_PUBLIC_`. A estratégia de runtime está em
[`codeform-variaveis-runtime-frontend-next-2-0.md`](codeform-variaveis-runtime-frontend-next-2-0.md).

## Testes

| Categoria | Onde | Comando |
|---|---|---|
| Unidade e componente (Jest, jsdom, Testing Library) | `*.spec.ts(x)` em `src/`, junto do código ou em `__tests__/` | `npm test -- <caminho>` |
| Guards de arquitetura | `*.grep.spec.ts` | `npm test -- <caminho>` |
| e2e (Playwright) | `e2e/` | `npm run e2e` |
| Mutação (Stryker), no fim da iniciativa | `stryker.config.json` | `npm run test:mutation` |

- Rode só os testes do que mudou, um de cada vez; a suíte inteira roda só no `ci:check` do release.
- ViewModel testa-se sem a tela; função de `application/` testa-se sem React.
- Regra de arquitetura nova ganha um guard.
- Como rodar, variáveis e portas: [`docs/engenharia/ambientes/execucao-de-testes.md`](../../ambientes/execucao-de-testes.md).

## Qualidade

- `npm run lint` roda `eslint .` e `lint:theme`.
- `npm run knip` acha código e dependência sem uso.

## Comentários

Ausência é o padrão. Só entra comentário que registra um *porquê* que o código não diz. A lista fechada e o
orçamento por tipo de arquivo estão na seção 5 do `CLAUDE.md` da raiz.

## Checklist de módulo ou tela nova

1. [ ] Rota em `app/` fina; a tela em `modules/<modulo>/presentation/views/`.
2. [ ] Dado do servidor no TanStack Query; estado só de tela em `useState` ou Zustand.
3. [ ] Chamada HTTP num `*.http-service.ts`, com resposta validada por schema Zod.
4. [ ] Schema em `application/schemas/`, tipo vindo de `z.infer`, mensagens em português.
5. [ ] Nenhum import de código interno de outro módulo; o comum foi para `core/` ou `shared/`.
6. [ ] Nenhum `NEXT_PUBLIC_`; variável nova segue o checklist do doc de runtime.
7. [ ] Texto, ícone e cor pelas primitivas e tokens do design system; `npm run lint` passa.
8. [ ] Testes do que mudou; guard para regra de arquitetura nova.
9. [ ] Documento da feature em `docs/features/<produto>/<conceito>/README.md`.
