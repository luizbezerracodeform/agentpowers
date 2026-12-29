# Testes — unidade, integração e e2e

<small class="doc-updated">Última atualização: 2026-12-21</small>

Este guia descreve **como rodar os testes** do monorepo, com foco no padrão de
**testes reais** (integração/e2e) que sobem Postgres + Redis de verdade via Docker.

A fonte da verdade dos comandos é o `package.json` de cada serviço e os scripts
em `services/lumia-backend/scripts/`.

---

## Pirâmide e onde os testes vivem

Os testes são **co-localizados por feature** (clean architecture), dentro de
`__tests__/` de cada módulo:

```
src/modules/<modulo>/__tests__/
  ├── unit/            # rápido, sem I/O externo — roda em qualquer lugar
  ├── workflow/        # lógica de workflow do Temporal (test server de time-skipping)
  ├── integration/     # exige Postgres/Redis reais (testes reais)
  └── e2e/             # fluxo ponta-a-ponta, exige infra real
```

- **`unit/`** — domínio, use cases, presenters, parsers, guards. **Não** abre
  socket nem fala com banco. Mocks/stubs cobrem as portas. Roda sem Docker.
- **`integration/`** e **`e2e/`** — exercitam o caminho real (Prisma + Postgres,
  Redis Streams, SSE sobre HTTP). São os **testes reais** — exigem a stack de
  infra de pó (ver abaixo).

Convenção AAA + estrutura por camada está detalhada em
[`docs/engenharia/metodology/backend-patterns/codeform-testes-backend.md`](../metodology/backend-patterns/codeform-testes-backend.md).

---

## Testes de unidade (sem infra)

```bash
cd services/lumia-backend
npm run test:unit            # todo spec fora de /__tests__/{integration,e2e,workflow}/

# frontend
cd apps/lumia-frontend
npx jest                     # jsdom; mocks de SSE/EventSource em src/__tests__/mocks
```

Inclui os **grep-guards** anti-regressão (ex.: `*.grep.spec.ts`), que rodam
`git grep` sobre o repo e **não** precisam de infra.

---

## Mutation testing (Stryker) — a barra de quem decide gasto

```bash
cd services/lumia-backend
npm run test:mutation                              # rotina: só as linhas alteradas na branch (vs origin/development)
npm run test:mutation -- alterados-arquivos        # os arquivos alterados, inteiros
npm run test:mutation -- work-management           # um módulo (pasta em src/modules/)
npm run test:mutation -- src/<a>.ts,src/<b>.ts     # um ou mais arquivos (precisam estar em faixas.json)
npm run test:mutation:t1                           # faixa t1 inteira (~1 h antes das duas fases)
npm run test:mutation:t2                           # faixa t2 inteira
npm run test:mutation:t3-1                         # faixa t3, em 4 sub-grupos (t3-1 a t3-4)
npm run test:mutation:todas                        # todas as faixas: leva horas
npm run test:mutation -- --mutate src/<arquivo>.ts # um alvo só, durante o desenvolvimento
```

**Faixas.** Os alvos moram em `services/lumia-backend/stryker/faixas.json`, agrupados pelo **custo de mutá-los**:
o número de specs próprios que `jest --listTests --findRelatedTests <arquivo>` arrasta, sem contar os 8 specs de
composição do Nest. O custo por mutante varia de ~0,5 s (1 spec leve) a ~130 s (~100 specs), e 183 dos 185 alvos
arrastam os mesmos 8 specs de composição, que carregam o app inteiro a cada mutante. Por isso o
`stryker.config.json` **exclui esses 8 specs**: na t1, nenhum dos 212 mutantes pendentes morre só por eles, e a faixa
cai de ~13 h para ~1 h. A prova é só da t1; um sobrevivente novo em t2/t3 se reverifica rodando apenas esses 8 specs
sobre a linha dele antes de tratá-lo como lacuna de teste.

| Faixa | Specs próprios | Quando rodar |
|---|---|---|
| `t1` | até 5 | `test:mutation:t1` (~1 h), por demanda |
| `t2` | 6 a 30 | por demanda (~1 h com as duas fases) |
| `t3-1` a `t3-4` | mais de 30 (quase tudo `document-templates`) | só por demanda; nada as executa sozinho |

Para saber a faixa de um arquivo novo, rode o `findRelatedTests` acima; as medições e a classificação estão em
[`docs/sprints/platform/1061-escopar-mutation-test-backend/`](../../sprints/platform/1061-escopar-mutation-test-backend/ESTUDO_01_CLASSIFICACAO_DOS_ALVOS_DO_MUTATION_TEST.md).

**O que ele mede.** Cobertura responde *"esta linha foi executada?"*; mutação responde *"se esta linha
estivesse errada, algum teste ficaria vermelho?"*. São perguntas diferentes: um arquivo com 100% de linha e
branch pode ter zero asserções úteis, e o único jeito de descobrir isso é estragar o código de propósito e
ver se alguém reclama. O Stryker gera os mutantes (troca `>` por `>=`, `&&` por `||`, apaga um `return`,
esvazia um literal…), roda os testes para cada um e reporta os que **sobreviveram** — cada sobrevivente é uma
afirmação que ninguém está fazendo.

**Quando é obrigatória.** Nas funções **puras que decidem gasto** — reprocessamento pago por provider,
reindexação com embedding, reabertura de documento. É o núcleo de `document-assurance/1-domain`, e a lista
está declarada em `stryker/faixas.json`. Alvo novo entra por **edição explícita** dessa lista: mutação sobre
a árvore inteira custaria horas e diluiria o sinal, e o que se quer proteger não é "todo o código", é a
decisão que custa dinheiro quando erra.

**Por que a rotina é "só o que mudou".** Cada mutante é uma execução completa dos testes relacionados: a t1 leva
~1 h e as demais, horas. Sem argumento, `npm run test:mutation` muta só as **linhas alteradas** dos alvos de `faixas.json` na
branch (inclusive não commitados; arquivo novo vai inteiro), em segundos por arquivo, e termina na hora se nenhum
mudou. Um mutante entra se está dentro de uma linha alterada, então uma mudança que só afeta o comportamento de
outra linha do arquivo não é recoberta: `alterados-arquivos` muta o arquivo inteiro. Mudar só um
spec não dispara nada: rode a faixa do alvo. O modo incremental (`reports/stryker-incremental.json`) reaproveita o
resultado da rodada anterior, e a segunda rodada de um arquivo sem mudança leva segundos.

O escopo é a suíte **unitária** (`__tests__/integration/`, `__tests__/e2e/` e `__tests__/workflow/` ficam de
fora): com integração no escopo, o Stryker subiria Postgres e Redis por mutante; com workflow, o test server
do Temporal. `npm run test:unit` continua sendo o caminho de todo dia, e nada nele muda.

**O gotcha do TypeScript, e a correção oficial.** Se um mutante sobrevive porque o Jest não relacionou o
arquivo mutado ao spec — típico quando o spec só importa **tipos** daquele arquivo, e o import é apagado na
compilação —, a correção documentada pelo Stryker é acrescentar o import vazio no spec:

```ts
import {} from '../caminho/do/arquivo-sob-teste.js';
```

**Nunca** desligue `enableFindRelatedTests`, e **nunca** tire o arquivo de `mutate` para o relatório ficar
verde: as duas coisas escondem o defeito em vez de corrigi-lo. Sobrevivente se mata com **asserção nova**.

**Memória e tempo.** Os runners rodam com `--max-old-space-size=6144` (medido em 4, 5 e 6 GB: 14, 10 e 8 runners
sem memória, no mesmo ritmo; heap dá estabilidade, não velocidade) e com concorrência 2. `maxTestRunnerReuse: 3` reinicia o runner a cada 3 execuções: o Jest em ESM vaza
memória e o runner chegava a 5-6 GB (medido em 10 min no mesmo arquivo: sem reinício 28 mutantes, com reinício a
cada 3, 58, e zero estouros). O teste inicial leva 4 a
6 min e estoura o limite padrão de 5 min nos alvos muito usados, por isso `dryRunTimeoutMinutes` está em 30. O sandbox fica em `<raiz>/stryker-tmp` (`tempDirName`), porque há specs
que resolvem `process.cwd()/../../contracts` e esse caminho não existe dentro do backend.

**Duas fases.** Nos três pacotes, `test:mutation` roda em duas fases. A fase 1 muta só com os specs **diretos** do
arquivo: os que o importam, achados subindo o grafo de imports pelos importadores de produção (até 3 níveis, no máximo
12 specs; entende o alias `@/` e `index`), sem cadastro (`scripts/mutation-specs.mjs`). A fase 2 reexecuta, contra todos
os specs relacionados, só os mutantes que sobreviveram, selecionados por linha e coluna exatas. Um mutante só fica vivo
se nenhum dos dois grupos o mata, então o resultado é o da rodada completa. Alvo sem spec direto vai direto para a
fase 2 (no backend, 20 dos 185 alvos). Um mutante que quebra o carregamento do módulo (`RuntimeError`) não conta na nota
e na fase 1 não esconde sobrevivente: ele reaparece na fase 2. A fase 1 precisa que os specs não dependam uns dos outros.

**Um Stryker por vez.** Nunca rode dois ao mesmo tempo: cada um sobe 2 runners de até 6 GB e divide o mesmo
`stryker-tmp`, e rodar em paralelo já esgotou a memória da máquina. Para interromper, `kill -INT` no processo
`stryker`; não use `pkill -f stryker`. Se mudou spec ou arquivo e o resultado parece velho, apague
`reports/stryker-incremental*.json`: o cache já deixou um sobrevivente antigo aparecer como atual.

**Medições (antes → depois).**

| O que | Antes | Depois |
|---|---|---|
| Rotina (só o que mudou), backend | ~2 h (lista inteira) | 8 s (1 linha) a 15 s (arquivo da t3) |
| Rotina, frontend / document-processing | lista inteira | 24 s / 4 s (1 linha) |
| `case-copy.ts` (84 mutantes) | 35 min 44 s | 1 min 54 s |
| `work-management` (305 mutantes) | ~3 h | 2 min 55 s |
| Faixa t1 (29 alvos, 1836 mutantes) | ~13 h | 59 min (sem as duas fases) |
| Faixa t2 (58 alvos, 2782 mutantes) | ~8 h | 59 min 29 s |
| 17 arquivos da t1 (conferência dos testes novos) | — | 39 min 37 s |
| `rule-draft.ts` do frontend (496 mutantes) | ~100 min | ~12 min (0 sobreviventes) |

A t3 (~16 mil mutantes) não foi medida inteira e não precisa ser: a rotina só muta as linhas alteradas.

**Estado dos sobreviventes.** Os sobreviventes que existiam antes da issue #1061 foram tratados nas faixas t1 e t2 do
backend e no `rule-draft.ts` do frontend: ou ganharam teste, ou, quando o mutante é equivalente, um
`// Stryker disable next-line <Mutator>: <motivo>`. Esse comentário cala **todos** os mutantes daquele mutador na linha,
então só vale onde nenhum outro é matável. A t3 e o restante do frontend ainda têm sobreviventes antigos.

**Frontend e document-processing.** Os dois têm o mesmo `npm run test:mutation`: sem argumento, muta só as linhas
alteradas dos alvos de `stryker.config.json` (1 linha levou 24 s no frontend e 4 s no document-processing);
`alterados-arquivos` muta os arquivos alterados inteiros e `test:mutation:todas` roda a lista inteira (a escolha de
módulo ou de arquivo por nome só existe no backend). O frontend usa 2 runners, porque o padrão (6, com jsdom) fez o mesmo ritmo
que 2 e pesa mais na memória. No frontend o reinício do runner não ajudou (46 contra 44 mutantes em 10 min), e o custo
por mutante vem dos specs relacionados: 14 por alvo na mediana, até 173 no pior (`rule-draft.ts` arrasta 98).

`thresholds.break = 100` — sobreviver é falhar o comando. O relatório sai em `reports/mutation/` e o sandbox
em `<raiz>/stryker-tmp/`; os dois são artefatos de execução e estão no `.gitignore`.

---

## Testes reais (integração/e2e) — Postgres + Redis via Docker

> ⚠️ **A suíte é hermética.** O `src/jest.setup.ts` carrega só o `.env.test`
> (versionado, sem segredo, o mesmo na máquina e no CI), nunca o `.env` de
> desenvolvimento. Os hosts dele (`test-postgres`, `test-redis`, `test-temporal`,
> `test-gcs`) só existem dentro do harness, e o setup recusa um `DATABASE_URL`
> cujo banco não termine em `_test`: fora do harness, a integração falha na
> conexão e nunca alcança o banco de dev
> ([ESTUDO 12 da No-Silent-Errors](../../sprints/_legacy/platform/Lumia-Document-Templates-No-Silent-Errors/ESTUDO_12_O_FECHAMENTO_DA_SPRINT_05_CONTRA_O_DESENHO_CORRETO.md)).

O harness vive em `services/lumia-backend/`:

- **`docker-compose.test.yml`** — `test-postgres`, `test-redis`, `test-temporal`
  e `test-gcs` (emulador `fake-gcs-server`), com healthcheck, e o serviço
  **`tests`**, que roda o Jest no runtime do serviço (o estágio `dev` do
  `Dockerfile`, com o Node fixado e o `node_modules` da imagem) dentro da rede
  do projeto. Sem `container_name` e sem porta no host: cada rodada é um
  projeto próprio, e duas rodadas nunca colidem. O Jest roda no layout do
  repositório, como no CI (`/repo/services/lumia-backend`, o repositório só
  para leitura), e o `node_modules` da imagem é copiado para um volume da rodada.
- **`scripts/test-integration.sh`** — sobe o projeto, roda `prisma generate` e
  `prisma migrate deploy` e a suíte no serviço `tests`. **Sempre derruba** o
  projeto no fim (`down -v`), e só ele.
- **`scripts/test-security.sh`** — mesma ideia, mas roda só o gate de segurança
  (anti-vazamento de tenant).

O host não precisa de Node nem de `node_modules`: só de Docker.

### Comandos

```bash
cd services/lumia-backend

# Suíte de integração inteira (sobe infra → migrate → roda → derruba)
npm run test:integration:docker

# Gate de segurança (anti-vazamento) — recomendado antes de PR sensível
npm run test:security:docker

# Subconjunto: passe os paths exatos, relativos ao backend
./scripts/test-integration.sh \
  src/modules/document-trees/__tests__/integration/api-integration/document-tree-events.controller.test.ts

# Unidade no mesmo runtime, sem subir a infra (os grep-guards inclusive)
mkdir -p node_modules
docker compose -f docker-compose.test.yml run --rm --no-deps tests \
  npm run test:unit -- --maxWorkers=2 <paths>
```

### Variáveis de ambiente do harness

| Variável               | Valor                                     | Para quê |
| ---------------------- | ----------------------------------------- | -------- |
| `COMPOSE_PROJECT_NAME` | `lumia-backend-test-<pid do script>`      | o projeto da rodada; sobrescreva para dar outro nome |
| `DATABASE_URL`, `REDIS_URL` | do `.env.test` (`test-postgres`, `test-redis`) | o banco `lumia_test` e o Redis do harness |
| `TEST_GCS_ENDPOINT`    | `http://test-gcs:4443`                    | endpoint do emulador GCS (use como `apiEndpoint` do SDK); só existe no serviço `tests` |
| `TEST_TEMPORAL_ADDRESS` | `test-temporal:7233`                     | o Temporal do harness; só existe no serviço `tests` |

### Storage (GCS) — emulador `fake-gcs-server`

Testes que tocam **Google Cloud Storage** (upload, download, dedup
content-addressed, signed URLs) rodam contra um **GCS de verdade emulado**:
o serviço `gcs` do `docker-compose.test.yml` usa
[`fsouza/fake-gcs-server`](https://github.com/fsouza/fake-gcs-server) com backend
**em memória** (estado some a cada `up`, mantendo os testes herméticos). O serviço
`tests` só sobe com o emulador saudável e recebe `TEST_GCS_ENDPOINT`.

**Como escrever um teste com GCS:**

```ts
import { Storage } from '@google-cloud/storage';

const endpoint = (process.env.TEST_GCS_ENDPOINT ?? '').trim();
const describeOrSkip = endpoint ? describe : describe.skip; // pula fora do harness

describeOrSkip('minha feature - storage (e2e)', () => {
  // 1) Passe o endpoint como `apiEndpoint` (NÃO use STORAGE_EMULATOR_HOST — ver abaixo).
  const storage = new Storage({ apiEndpoint: endpoint, projectId: 'test' });
  const bucketName = 'lumia-attachments-test';

  beforeAll(async () => {
    // 2) Crie o bucket pela JSON API crua do emulador (independe de quirks do SDK).
    const res = await fetch(`${endpoint}/storage/v1/b?project=test`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name: bucketName }),
    });
    if (res.status !== 200 && res.status !== 409) throw new Error('bucket falhou');
  });

  // 3) Use o SDK normalmente: file.save / getMetadata / bucket.getFiles, etc.
});
```

> ⚠️ **Não exporte `STORAGE_EMULATOR_HOST`.** Com o `fake-gcs-server` (validado na
> v1.54.0 + `@google-cloud/storage` atual), essa env coloca o SDK em "modo
> emulador" e os GETs de **metadata/list passam a responder 404**. O caminho
> confiável é injetar `apiEndpoint` explicitamente — por isso o harness expõe
> `TEST_GCS_ENDPOINT` (e **não** `STORAGE_EMULATOR_HOST`). Como o código de
> produção instancia `new Storage({ projectId })` sem `apiEndpoint`, os testes que
> exercitam GCS constroem o client com `apiEndpoint` e injetam no serviço/adapter.

Referência viva: [`gcs-object-storage-dedup.integration.test.ts`](../../../services/lumia-backend/src/modules/shared/object-storage/__tests__/integration/gcs-object-storage-dedup.integration.test.ts)
(dedup content-addressed: 5 escritas alternando 2 conteúdos → 2 objetos no bucket).

### Quando a feature precisa de runtime/sandbox

Benchmarks e e2e que dependem de gRPC do Sandbox Manager / Data Plane / Tool
Runner têm pré-requisitos próprios — ver
[`services/lumia-backend/scripts/README.md`](../../../services/lumia-backend/scripts/README.md).

### Load/soak test do reconcile (memória) — WS6 / BB-DCH-12

O reconcile completo do `workspace-runtime` é provado contra regressão de memória
por um teste **hermético** (sem Postgres/GCS reais): o sandbox e o storage são
**dublados em streaming** — geram/consomem bytes em chunks e nunca materializam o
arquivo inteiro. Assim, o único ponto capaz de inflar a heap em proporção ao
tamanho dos arquivos é uma regressão no código sob teste (ex.: voltar a usar
`Buffer.concat`/`readStreamToBytes`). Por ser hermético, roda no lane de
integração **sem** docker:

```bash
cd services/lumia-backend
npm run test:integration -- runtime-reconcile-load
```

Escala (soak mais agressivo) via env:

```bash
RECONCILE_LOAD_FILE_COUNT=2000 \
RECONCILE_LOAD_LARGE_BYTES=$((32*1024*1024)) \
  npm run test:integration -- runtime-reconcile-load
```

**Interpretação:** o teste compara o pico de heap entre duas runs de mesma
**contagem** de arquivos e **tamanhos** diferentes. Com streaming o pico fica
plano (a diferença de bytes não fica residente); com bufferização ele cresceria
~`concorrência × tamanho-do-arquivo`. Falha = o pico cresceu junto com o tamanho
total → sinal de materialização. A linha `[reconcile-load] ...` no stdout mostra
o total streamado e os picos medidos. Opcional: `--expose-gc` no `NODE_OPTIONS`
estabiliza o baseline (não é requisito).

---

## lumia-agents — integração com Postgres descartável

Os testes do runner Python ficam em `services/lumia-agents/tests/`: `unit/` sem I/O, e `integration/` contra um
Postgres de verdade. O Postgres de cada módulo de teste é **subido e derrubado pelo próprio teste**, com o
[`testcontainers`](https://testcontainers-python.readthedocs.io/) (imagem `postgres:15`, a mesma de dev, com limite de
memória): nada é compartilhado com a stack de dev, e não há compose de teste a subir antes.

```bash
cd services/lumia-agents
uv run pytest                     # a suíte inteira, unidade e integração
uv run pytest tests/integration   # só a integração
```

Exige Docker acessível a quem roda o `pytest`. Rodando o `pytest` de dentro de um container, monte o socket do Docker
e use a rede do host (`-v /var/run/docker.sock:/var/run/docker.sock --network host`), para o teste alcançar a porta do
Postgres que ele subiu.

---

## Boas práticas

- **Teste o comportamento real, não simule.** Integração/e2e exercitam Postgres
  e Redis de verdade pelo harness — não troque por mocks só para “passar”.
- **Seed completo.** Um teste de integração deve semear **todas** as linhas das
  quais depende (org, workspace, membership, sessão de auth). FK violada
  (`Foreign key constraint violated on ...`) quase sempre é seed faltando.
- **Stub completo do contrato.** Ao injetar um stub de service no
  `Test.createTestingModule`, implemente **todos** os métodos que o caminho sob
  teste invoca (inclusive heartbeats/renews periódicos) — senão um timer pode
  estourar `is not a function` e derrubar o processo do Jest.
- **Limpe recursos no `afterEach`/`afterAll`.** Conexões SSE, clientes Redis
  duplicados (`duplicate-redis-client.ts`) e timers precisam ser encerrados; o
  harness derruba a infra, mas handles abertos atrasam/quebram o teardown.
- **Rode a integração só pelo harness.** Cada rodada é um projeto próprio, sem
  porta no host, e convive com o stack de dev e com outra rodada.
