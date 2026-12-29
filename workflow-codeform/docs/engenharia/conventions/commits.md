# Conventional Commits

<small class="doc-updated">Última atualização: 2026-12-03</small>

Este guia explica o padrão de mensagem de commit do monorepo Lumia e como ele alimenta o ciclo de release automatizado com `release-please`. O nome da branch está em [branchs.md](./branchs.md).

---

## Por que padronizar?

Commits convencionais não são burocracia — eles são a entrada do pipeline de automação. O `release-please` lê o histórico de commits para:

- decidir se haverá uma nova versão (e qual tipo: patch, minor, major);
- gerar o `CHANGELOG.md` de cada serviço;
- atualizar o arquivo `VERSION`;
- criar a tag Git e a GitHub Release.

Se o commit não segue o padrão, o `release-please` ignora aquele commit. Nada quebra, mas a versão não avança e o changelog fica incompleto.

---

## Conventional Commits

### Formato

```
type(scope): descricao
```

O `release-please` lê o **histórico de commits** (não o título do PR) e atribui cada commit a um serviço pelo **caminho dos arquivos**. Por isso a regra de ouro é: **cada commit toca um único serviço** e usa o `scope` daquele serviço. O **título do PR**, por outro lado, deve ser **não-convencional** (veja ["O título do PR não é convencional"](#o-título-do-pr-não-é-convencional)).

### Regras

- Tudo em **lowercase** (exceto nomes próprios ou siglas quando inevitável).
- Sem ponto final no título.
- Título deve ser **imperativo**: "adiciona", "corrige", "remove" (não "adicionado", "corrigido", "foi removido").
- Máximo de ~72 caracteres no título.
- Corpo e footer são opcionais, mas recomendados para mudanças complexas.

### Exemplos corretos

```
feat(lumia-backend): adiciona eventos de billing
fix(lumia-auth): corrige politica de login local
ci(lumia-agents): ajusta setup do uv
docs(monorepo): documenta fluxo de release
refactor(lumia-frontend): extrai contexto de autenticacao
perf(pagamentos-backend): otimiza query de listagem
test(lumia-backend): adiciona testes unitarios de workspace
build(lumia-frontend): atualiza react para versao 19
chore(infra): remove dependencia legada do dev-cli
revert(lumia-auth): reverte remocao do provedor oauth
```

### Exemplos incorretos e por quê

| Commit (errado)                                          | Problema                                                  |
| -------------------------------------------------------- | --------------------------------------------------------- |
| `Feature: adiciona billing`                              | `Feature` não é um type válido; falta o scope             |
| `fix(lumia-auth): Corrigido o login.`                    | maiúscula no início, ponto final, verbo no passado        |
| `feat: adiciona eventos de billing`                      | falta o scope entre parênteses                            |
| `feat(lumia-backend, pagamentos-backend): muda contrato` | dois scopes não são suportados; use o scope mais afetado  |
| `WIP`                                                    | sem type, sem scope, sem descrição                        |
| `fix stuff`                                              | sem type, sem scope                                       |

---

## Types oficiais

| Type       | Quando usar                                             | Impacto na versão |
| ---------- | ------------------------------------------------------- | ----------------- |
| `feat`     | Nova funcionalidade visível ao usuário ou ao sistema    | **minor** (0.X.0) |
| `fix`      | Correção de bug                                         | **patch** (0.0.X) |
| `perf`     | Melhoria de performance mensurável                      | **patch** (0.0.X) |
| `revert`   | Reverte um commit anterior                              | **patch** (0.0.X) |
| `refactor` | Refatoração interna sem mudança de comportamento        | sem versão        |
| `docs`     | Alterações apenas em documentação                       | sem versão        |
| `test`     | Adição ou correção de testes                            | sem versão        |
| `build`    | Alterações no sistema de build, dependências            | sem versão        |
| `ci`       | Alterações em pipelines e configurações de CI/CD        | sem versão        |
| `chore`    | Manutenção geral sem impacto em produção                | sem versão        |

> **Atenção:** Types que não geram versão (`refactor`, `docs`, `test`, `build`, `ci`, `chore`) ainda aparecem no `CHANGELOG.md`, mas o `release-please` só bumpa a versão se existir pelo menos um `feat`, `fix`, `perf` ou `revert` no ciclo.

---

## Scopes oficiais

O scope indica qual pacote ou área do monorepo é afetado pelo commit.

| Scope                      | Localização no repo                    |
| -------------------------- | -------------------------------------- |
| `lumia-frontend`           | `apps/lumia-frontend/`                 |
| `lumia-auth`               | `apps/lumia-auth/`                     |
| `lumia-landing-page`       | `apps/lumia-landing-page/`             |
| `lumia-backend`            | `services/lumia-backend/`              |
| `lumia-document-processing`| `services/lumia-document-processing/`  |
| `pagamentos-backend`       | `services/pagamentos-backend/`         |
| `iam-control-plane`        | `services/iam-control-plane/`          |
| `lumia-agents`         | `services/lumia-agents/`           |
| `lumia-sandbox-manager`    | `runtimes/lumia-sandbox-manager-go/`   |
| `lumia-tool-runner`        | `runtimes/lumia-tool-runner-go/`       |
| `lumia-sandbox-exec`       | `runtimes/lumia-sandbox-exec/`         |
| `litellm`                  | `infra/litellm/`                       |
| `dev-cli`                  | ferramentas de desenvolvimento local   |
| `monorepo`                 | configurações raiz do monorepo         |
| `infra`                    | infraestrutura e IaC                   |
| `ci`                       | workflows do GitHub Actions            |
| `docs`                     | documentação (`docs/`)                 |
| `release`                  | configurações de release               |

> **Dica:** O `scope` do commit é o serviço que aquele commit toca. Numa branch `feat/722-billing-events` que mexe em backend e frontend, são dois commits: `feat(lumia-backend): ...` e `feat(lumia-frontend): ...`.

---

## Breaking Changes

Uma breaking change indica que a versão **major** deve ser bumped (ex: de `0.x.x` para `1.0.0`). Há duas formas de sinalizar.

### Forma 1 — ponto de exclamação no título

```
feat(lumia-backend)!: altera contrato de criacao de workspace
```

### Forma 2 — footer `BREAKING CHANGE`

```
feat(lumia-backend): altera contrato de criacao de workspace

Adiciona campo `planId` obrigatorio ao payload de criacao.

BREAKING CHANGE: organizationId nao e mais aceito como identificador
principal. Clientes devem migrar para o campo workspaceId.
```

Ambas as formas produzem o mesmo efeito no versionamento. Use o footer quando quiser detalhar o impacto da breaking change para quem lê o CHANGELOG.

> **Nota sobre `bump-minor-pre-major`:** Enquanto o serviço está em versão `0.x.x`, breaking changes incrementam o **minor** em vez do major. Isso é intencional — a flag `bump-minor-pre-major: true` está configurada para todos os pacotes. Quando um serviço atingir `1.0.0`, breaking changes passarão a incrementar o major normalmente.

---

## Commits com corpo e footer

Para mudanças complexas, use o corpo do commit para explicar o "por quê".

```
fix(lumia-auth): corrige expiração prematura de token JWT

O token expirava 5 minutos antes do previsto porque o servidor
de autenticacao usava UTC enquanto o calculo de expiracao assumia
o fuso horario local.

Closes #142
```

### Estrutura completa

```
type(scope): titulo em imperativo, lowercase, sem ponto final

Corpo opcional explicando a motivacao e o contexto da mudanca.
Pode ter varios paragrafos. Linha em branco separa titulo do corpo.

Footer-Token: valor
BREAKING CHANGE: descricao do que quebra e como migrar
Closes #123
```

---

## Commits que afetam múltiplos serviços

> **Importante — leia antes:** o `release-please` decide a qual serviço uma mudança pertence pelos **caminhos dos arquivos** que o commit altera, **não** pelo `scope` da mensagem. O `scope` é só o rótulo do texto no changelog. Detalhes e estudo de caso em [release-please.md](../deploy/release-please.md).

Consequência: se um único commit toca arquivos de dois serviços, a entrada aparece no `CHANGELOG.md` dos **dois** — independentemente do scope que você escreveu. Trocar o scope **não** evita isso.

### Regra — um commit por serviço (PR pode ser multi-serviço)

O monorepo é versionado de forma **independente por serviço**. Uma feature que cruza serviços fica num **único PR**, mas com **um commit por serviço**:

```
# Mesmo PR, commits separados:
feat(lumia-backend): expoe endpoint de webhook de pagamento
feat(pagamentos-backend): implementa disparo de webhook
```

Assim cada commit toca só os caminhos de um serviço e o roteamento fica correto. **Nunca** misture serviços no mesmo commit.

> O CI **falha** se algum *commit* do PR toca mais de um serviço versionado. Veja [release-please.md#enforcement-no-ci](../deploy/release-please.md#enforcement-no-ci).

---

## O título do PR não é convencional

Todo PR é mergeado com **"Create a merge commit"** (squash e rebase estão desabilitados). O merge commit **herda o título do PR**. Por isso:

- O **título do PR deve ser NÃO-convencional** (rótulo livre). Se fosse convencional (`feat(...): ...`), o `release-please` leria essa linha no merge commit e a atribuiria a **todos** os serviços tocados pelo PR → poluição.
- Quem alimenta o changelog são os **commits individuais** (cada um conventional e de 1 serviço), não o título do PR.

```
# Título do PR (merge commit → development): rótulo livre
Backbone realtime canônico + edge HTTP/2 (F9–F16)        ✅
feat(lumia-backend): backbone realtime                    ❌ (convencional → polui)
```

O **promote** (`development → main`) segue a mesma regra: merge commit + título não-convencional (ex.: `Promote development to main`). Veja [release-please.md](../deploy/release-please.md).

---

## Fluxo completo resumido

```
1. Cria branch: feat/722-billing-events
   (scope = serviço principal; "monorepo" se for cross-cutting)

2. Commits — UM serviço por commit, conventional:
   feat(lumia-backend): adiciona eventos de billing
   feat(lumia-frontend): exibe eventos de billing na UI
   (cure com git rebase -i: nada de wip/typo)

3. Abre PR para development
   Título do PR: NÃO-convencional → "Eventos de billing (backend + UI)"

4. Merge commit em development ("Create a merge commit")
   → os commits individuais (1 serviço cada) entram no histórico

5. PR de promote: development → main (merge commit)
   Título NÃO-convencional: "Promote development to main"
   → os commits (1 serviço cada) chegam em main

6. release-please lê os commits desde a última release
   → Abre Release PR atualizando CHANGELOG.md e VERSION de CADA serviço tocado

7. Humano revisa e mergeia a Release PR
   → release-please cria tags por serviço (ex.: lumia-backend/v0.2.0)
   → release-please cria GitHub Releases

8. Workflow de deploy detecta a tag <serviço>/v*
   → Builda imagem Docker → atualiza k8s-server → ArgoCD aplica
```

---

## Checklist antes de abrir o PR

- [ ] A branch segue [branchs.md](./branchs.md): `<tipo>/<n>-<nome-curto>` (`<n>` = número da issue)
- [ ] **Cada commit toca 1 serviço** e segue `type(scope): descricao` (scope = o serviço)
- [ ] `type` e `scope` são da lista oficial; título do commit em lowercase, imperativo, sem ponto final
- [ ] **O título do PR é NÃO-convencional** (rótulo livre)
- [ ] Se houver breaking change: `!` no commit ou `BREAKING CHANGE:` no footer
- [ ] PR aponta para a branch correta (`development` para trabalho normal)
- [ ] Merge via **"Create a merge commit"**

---

## Referências

- [release-please.md](../deploy/release-please.md) — como o release-please roteia por path, a receita de merge e como não poluir changelogs
- [Manual de deploy](../deploy/README.md) — fluxo completo de release e deploy
- [issues.md](./issues.md) — criação de issues e como linkagem a commits e PRs
- [Conventional Commits spec](https://www.conventionalcommits.org/en/v1.0.0/)
- `.github/release-please-config.json` — configuração dos pacotes e changelog
- `.github/pull_request_template.md` — template padrão de PR
