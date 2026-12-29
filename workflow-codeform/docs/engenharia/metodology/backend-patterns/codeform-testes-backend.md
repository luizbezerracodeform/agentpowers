# Testes do backend TypeScript (Jest)

<small class="doc-updated">Última atualização: 2026-12-07</small>

Vale para os serviços NestJS (`lumia-backend`, `lumia-document-processing`, `iam-control-plane`,
`pagamentos-backend`). A arquitetura que os testes seguem está em
[`codeform-padronizacao-backend-typescript-v5.md`](codeform-padronizacao-backend-typescript-v5.md). Como rodar,
variáveis e conflito de porta: [`docs/engenharia/ambientes/execucao-de-testes.md`](../../ambientes/execucao-de-testes.md).

## Três categorias

A categoria vem do **dublê de teste** que o teste usa, não do tamanho dele. Os testes ficam dentro do módulo,
em `src/modules/<modulo>/__tests__/`.

| Categoria | Pasta | Dublê | Sufixo |
|---|---|---|---|
| Unidade | `unit/` | sem I/O externo; fakes e mocks dos contratos | `*.spec.ts`, `*.grep.spec.ts` |
| Workflow | `workflow/` | servidor de teste do Temporal com tempo acelerado e activities simuladas; replay de histórico real | `*.workflow.spec.ts`, `*.replay.spec.ts` |
| Reais | `integration/`, `e2e/` | Postgres e Redis de verdade | `*.integration.test.ts`, `*.e2e.spec.ts` |

Dentro de `unit/`, espelhe as camadas (`1-domain`, `2-application`, `3-interface-adapters`,
`4-infrastructure`). Harnesses e fakes em memória ficam em `helpers/` e `support/`.

## Como escrever

- Padrão AAA (Arrange, Act, Assert) e nome que diz o comportamento esperado.
- TDD quando a lógica é isolável: teste que falha, mínimo para passar, refactor. Nunca mude um teste existente
  para fazê-lo passar.
- Domínio e aplicação testam com fakes dos contratos; nada de banco nem framework.
- Recusa esperada é `Result.fail`: afirme o `code`, não a frase.
- Teste de integração semeia e limpa o próprio dado; não depende de ordem.
- Regra de arquitetura nova ganha um guard `*.grep.spec.ts`.
- Workflow do Temporal: crie o ambiente só por `createWorkflowTestEnvironment()`
  (`src/test-setup/temporal-test-environment.ts`); nunca chame `TestWorkflowEnvironment.createTimeSkipping()`.

## O que roda onde (`lumia-backend`)

| Para | Comando |
|---|---|
| Unidade | `npm run test:unit` |
| Workflow | `npm run test:workflow` |
| Reais (infra isolada via `docker-compose.test.yml`) | `npm run test:integration:docker` ou `./scripts/test-integration.sh <caminhos>` |
| Segurança (anti-vazamento entre organizações) | `npm run test:security:docker` |
| Mutação (Stryker), no fim da iniciativa | `npm run test:mutation` |

- Nunca rode `jest` direto em teste real: o `.env` de desenvolvimento aponta para hosts da rede Docker.
- Em `lumia-document-processing` não existe `test:integration:docker`; use `npm run test:integration`.
- Teste real nunca escreve no bucket GCS real; o harness usa o emulador `fake-gcs-server`.
- Rode só os testes do que mudou, um de cada vez. A suíte inteira roda só no `ci:check` do release.
- Não há meta global de cobertura; a barra de qualidade dos testes é a mutação.
