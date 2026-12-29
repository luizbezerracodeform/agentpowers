# Variáveis de runtime no frontend Next.js

<small class="doc-updated">Última atualização: 2026-12-03</small>

Vale para `apps/lumia-frontend`. Objetivo: **uma imagem Docker só** serve dev, homologação e produção; o
ambiente muda pelas variáveis do contêiner, **sem novo build**.

## O problema

No Next.js, variável com prefixo `NEXT_PUBLIC_` é gravada no JavaScript **na hora do build**. Uma imagem
buildada com a URL de dev continuaria apontando para dev em produção. Por isso `NEXT_PUBLIC_` é proibido.

## A solução

O mesmo código roda em dois lugares, e um helper esconde a diferença:

| Onde o código roda | De onde a variável vem |
|---|---|
| Servidor (Server Components, route handlers) | `process.env`, preenchido pelo contêiner |
| Navegador (Client Components) | `window.__APP_ENV__`, preenchido pelo arquivo `/env.js` |

```plaintext
1. O contêiner inicia
   └─ docker-entrypoint.sh roda `envsubst` sobre public/env.template.js
      └─ grava public/env.js com os valores reais
      └─ inicia o Next (`node server.js`, ou `npm run dev` em modo dev)

2. O navegador carrega
   └─ o layout injeta <Script src="/env.js" strategy="beforeInteractive" />
   └─ window.__APP_ENV__ existe antes de o React hidratar
   └─ o código chama `env.API_URL` e o helper lê dali
```

## Peças

| Peça | Arquivo | Papel |
|---|---|---|
| Molde | `public/env.template.js` | Lista as variáveis que o **navegador** precisa, como `"${NOME}"` |
| Geração | `docker-entrypoint.sh` | Roda `envsubst` do molde para `public/env.js` no boot |
| Imagem | `Dockerfile` | Estágios `dev` e `prod` (Next `standalone`, `node:24-alpine`); instala `gettext` para ter o `envsubst` |
| Layout | `src/app/layout.tsx` | Carrega o `/env.js` com `beforeInteractive` |
| Helper | `src/shared/runtime-env.ts` | Objeto `env`, com um getter por variável |
| Middleware | `middleware.ts` | O `matcher` exclui `env.js`, para ele não passar pelo middleware |
| Compose local | `docker-compose.yml` | Valores padrão de desenvolvimento |

O `env.js` é um arquivo **público**: tudo que entra no `env.template.js` fica visível a qualquer visitante.

## Como usar

Em qualquer lugar do código (servidor ou navegador):

```typescript
import { env } from '@/shared/runtime-env';

const url = env.API_URL;
```

- Variável obrigatória lança erro com mensagem em português quando está vazia (`API_URL`, `OIDC_URL`,
  `OIDC_CLIENT_ID`, os IDs de assistente do chat).
- Variável opcional devolve um padrão: `ENV_NAME` vira `local`, as flags viram `false`, URLs viram `''`.
- Flag booleana vale `true` só quando a variável é exatamente `"true"`.

## Checklist: adicionei uma variável

1. [ ] `src/shared/runtime-env.ts`: o tipo `EnvConfig`, a chave em `EnvKey` e o getter em `env`, com padrão ou erro.
2. [ ] Se o **navegador** usa: `public/env.template.js`.
3. [ ] `docker-compose.yml`: o valor padrão local.
4. [ ] O ambiente de deploy recebe a variável (homologação e produção).
5. [ ] Nenhum `NEXT_PUBLIC_`.
6. [ ] Nenhum segredo no `env.template.js`. Chave privada e senha só no servidor, lidas por `process.env`, e sem
   getter no `env` se o navegador não precisa dela.

## Valores de `ENV_NAME`

`ENV_NAME` é só o rótulo do ambiente (`local`, `hml`, `prod`...), usado em telemetria. Ele **não** escolhe o
modo de execução do contêiner: quem decide é `MODE` ou `NODE_ENV`.
