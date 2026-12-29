# Padronização do backend TypeScript (NestJS)

<small class="doc-updated">Última atualização: 2026-12-07</small>

Vale para os serviços NestJS do monorepo: `lumia-backend`, `lumia-document-processing`, `iam-control-plane` e
`pagamentos-backend`. O módulo de referência é `services/lumia-backend/src/modules/work-management`.
Para saber *se* uma regra vale hoje, o código manda: este documento descreve o que o código já segue e o que
os linters e os guards (`*.grep.spec.ts`) cobram.

Stack: NestJS 11, Prisma, PostgreSQL, Redis, Temporal, Zod e `class-validator`. Imports relativos terminam em
`.js` (ESM).

## Idiomas


| O quê                                          | Idioma                    |
| ---------------------------------------------- | ------------------------- |
| Código (variáveis, funções, classes, arquivos) | inglês                    |
| Mensagens de log e de erro de validação        | português                 |
| Comentários                                    | poucos; ver "Comentários" |


## As 4 camadas

Cada módulo vive em `src/modules/<modulo>/` e tem as 4 pastas numeradas. A dependência vai sempre de fora
para dentro.


| Camada                 | Contém                                                                                           | Pode depender de            | Não pode                                   |
| ---------------------- | ------------------------------------------------------------------------------------------------ | --------------------------- | ------------------------------------------ |
| `1-domain`             | entidades, value objects, serviços de domínio puros, contratos (`*.contract.ts`), erros, eventos | nada                        | decorators do Nest, framework, banco, HTTP |
| `2-application`        | casos de uso (`*.usecase.ts`), serviços de aplicação, schemas Zod de entrada                     | `1-domain`                  | acessar banco ou HTTP direto               |
| `3-interface-adapters` | controllers (`web-controllers/`), DTOs (`api-dto/`), mappers, guards, interceptors, gateways     | `1-domain`, `2-application` | regra de negócio                           |
| `4-infrastructure`     | repositórios Prisma (`repository-adapters/`), adapters, serviços técnicos, consumers, `di/`      | todas                       | regra de negócio                           |


Estrutura de um módulo:

```plaintext
src/modules/<modulo>/
├── <modulo>.module.ts
├── __tests__/{unit,integration,workflow,e2e,helpers}/
├── 1-domain/{entities,value-objects,services,contracts,errors,constants}/
├── 2-application/{use-cases,services,schemas,contracts}/
├── 3-interface-adapters/{web-controllers,api-dto,mappers}/
└── 4-infrastructure/{repository-adapters,adapters,services,di}/
```

Só as pastas de que o módulo precisa existem. Não crie pasta vazia por simetria.

## Entre módulos

Um módulo age no domínio de outro **só pela borda que o dono publicou**. Nunca importe repositório, serviço
interno ou entidade de outro módulo, e nunca faça deep import. As dependências são unidirecionais. Faltou
capacidade: estenda a borda do módulo dono. O detalhe e os exemplos (`work-management`) estão no `CLAUDE.md` da
raiz, seção "Canonical Boundaries Between Modules".

Já existem no `shared` e não se recriam: `Result`, `LoggerContract`, `UnitOfWorkContract`, PrismaClient
(singleton `@Global`), Redis, Throttler, outbox, Temporal e Realtime/SSE.

## Decorators e injeção de dependências

- **`1-domain`** nunca tem decorator.
- **`2-application`** é pura: use cases recebem dependências pelo constructor. Hoje há exceções (alguns módulos
usam `@Injectable` e `@Inject` na aplicação); código novo não segue a exceção.
- **`3-interface-adapters`** é onde decorators do Nest vivem: controllers, guards, interceptors, DTOs.
- **Repositórios e serviços de infraestrutura** não usam `@Injectable`: são montados por `useFactory`.

Em `4-infrastructure/di/`:

- `<modulo>.tokens.ts` define os tokens como `Symbol`, agrupados em um objeto `<MODULO>_TOKENS`.
- `<modulo>.providers.ts` liga token → implementação com `useFactory`, tipando o retorno pelo contrato.
- Montagem que não cabe em uma linha vira arquivo `*.factory.ts` na mesma pasta.

Consumidores dependem do **contrato** (token), nunca da classe concreta.

## Entidades e value objects

- Construtor privado; criação por `static create(...)` e reconstrução do banco por `fromPrimitives(...)`.
- Estado em `private readonly props`; mudar estado devolve nova instância.
- Validação na criação, não espalhada pelos use cases.
- Contratos: um por responsabilidade, nome `<Nome>Contract`, sempre em `1-domain/contracts/`.

## Erros: `Result` em vez de exceção

`Result<T, E>` (`shared/result`) é o desfecho de toda operação que pode recusar. Exceção é para bug do
programa, não para recusa esperada.

- Falha: `Result.fail({ code, message, details? })`. O `code` é o que o consumidor decide; a frase é só para
humano.
- Códigos de erro ficam em `1-domain/errors/` (ou junto da entidade que o dono) como constantes nomeadas.
- Quem precisa tratar todas as falhas declara `E` como união fechada; assim um código novo não compila até
alguém decidir o que ele responde.
- A tradução `code → HTTP` fica num mapper de `3-interface-adapters/mappers/` (ex.:
`work-result-http.mapper.ts`), nunca no use case.
- Dentro de uma transação, `ScopedOperationFailedError` carrega a recusa para fazer o rollback.

## Transações, eventos e efeitos pós-commit

- Transação: o caller abre pelo `UnitOfWorkContract` (`unitOfWork.run(...)`). Para entrar na transação de
outro módulo, use `ScopedUnitOfWork`.
- Evento que precisa sobreviver a falha: grave no **outbox** na mesma transação; o dispatcher entrega depois do
commit. Realtime e automações saem do outbox.
- Workflows e activities do **Temporal** têm a ordem dos `await`s como parte do histórico: mudar a ordem quebra
o replay determinístico.

## Logs

- Contrato: `LoggerContract` (`shared/logger`), token `LOGGER_TOKENS.LOGGER`. Métodos `info`, `warn`, `error`,
`debug`, sempre com `message` e um `context` estruturado.
- `console.log/warn/error` são proibidos em código de produção.
- Nunca registre senha, token, chave de API nem dado pessoal completo; mascare (`***`, primeiros e últimos
caracteres, CPF e e-mail parciais).

## Validação de entrada

- **DTO de API** (`3-interface-adapters/api-dto/*.dto.ts`): classes com `class-validator`. Mensagens em
português, tipos e tamanhos validados, texto normalizado (`trim`, e-mail em minúsculas).
- **Schema de aplicação** (`2-application/schemas/*.schema.ts`): Zod, quando a entrada é um documento
estruturado (por exemplo, rascunho de workflow).
- A validação de formato fica na borda; a regra de negócio fica no domínio.

## Contrato de API

O contrato é o DTO de API (`class-validator`), que o frontend espelha com um schema Zod no `http-service`. Não há
especificação OpenAPI versionada nem mock server; só o `pagamentos-backend` expõe Swagger (`@nestjs/swagger`).
Mudar o DTO de uma rota pública é mudança de contrato: pare e pergunte antes.

## Nomes de arquivos


| O quê              | Padrão                                                                           |
| ------------------ | -------------------------------------------------------------------------------- |
| Entidade, agregado | `<nome>.entity.ts`, `<nome>.aggregate.ts`                                        |
| Value object       | `<nome>.value-object.ts`                                                         |
| Caso de uso        | `<acao>.usecase.ts`                                                              |
| Contrato           | `<nome>.contract.ts` (repositório: `<entidade>.repository.contract.ts`)          |
| Repositório        | `<entidade>-<tecnologia>.repository.ts` (ex.: `work-space-prisma.repository.ts`) |
| Controller         | `<responsabilidade>.controller.ts`; um por contexto (login num, sessão noutro)   |
| DTO                | `<nome>.dto.ts`                                                                  |
| Mapper             | `<nome>.mapper.ts`                                                               |
| Tokens e providers | `<modulo>.tokens.ts`, `<modulo>.providers.ts`                                    |
| Factory            | `<nome>.factory.ts`                                                              |
| Teste              | ver a próxima seção                                                              |


## Testes

Três categorias, definidas pelo **dublê de teste** que usam, não pelo tamanho. Ficam dentro do módulo, em
`__tests__/`.


| Categoria                                                                                                             | Pasta                                      | Sufixo                                   | Comando (`lumia-backend`)         |
| --------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ | ---------------------------------------- | --------------------------------- |
| Unidade (sem I/O externo; inclui guards de regressão)                                                                 | `__tests__/unit/`                          | `*.spec.ts`, `*.grep.spec.ts`            | `npm run test:unit`               |
| Workflow (lógica do Temporal com ambiente de tempo acelerado e activities simuladas, mais o replay de histórico real) | `__tests__/workflow/`                      | `*.workflow.spec.ts`, `*.replay.spec.ts` | `npm run test:workflow`           |
| Reais (Postgres + Redis de verdade)                                                                                   | `__tests__/integration/`, `__tests__/e2e/` | `*.integration.test.ts`, `*.e2e.spec.ts` | `npm run test:integration:docker` |


- Dentro de `unit/`, espelhe as camadas: `unit/1-domain/...`, `unit/2-application/...`.
- Apoio de teste (harnesses, fakes em memória) fica em `__tests__/helpers/` e `__tests__/support/`.
- Escopo: rode só os testes do que mudou, um de cada vez. A suíte inteira roda só no `ci:check` do release.
- O servidor de teste do Temporal é criado **só** por `createWorkflowTestEnvironment()`
(`src/test-setup/temporal-test-environment.ts`); nunca chame `TestWorkflowEnvironment.createTimeSkipping()`
direto.
- Teste real nunca escreve no bucket GCS real; use o harness isolado (`docker-compose.test.yml`, `fake-gcs`).
- Não há meta de cobertura global configurada. A barra de qualidade dos testes é a mutação (Stryker), rodada no
fim da iniciativa.
- Guards (`*.grep.spec.ts`) travam regras de arquitetura: ausência de deep import, dependência reversa,
executor sem catálogo. Regra nova de arquitetura ganha um guard.

Como rodar, variáveis e conflito de porta: [`docs/engenharia/ambientes/execucao-de-testes.md`](../../ambientes/execucao-de-testes.md).
Padrão de teste por módulo: [`codeform-testes-backend.md`](codeform-testes-backend.md).

## Comentários

Ausência é o padrão. Só entra comentário que registra um *porquê* que o código não consegue dizer. A lista
fechada de categorias, os anti-padrões e o orçamento por tipo de arquivo estão na seção 5 do `CLAUDE.md` da raiz.