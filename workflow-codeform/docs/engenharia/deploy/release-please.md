# Release Please — como funciona e a receita de merge do monorepo

<small class="doc-updated">Última atualização: 2026-12-03</small>

Este documento explica **como o `release-please` decide a qual serviço cada mudança pertence**, qual a armadilha que mistura o changelog de um serviço no de outro, e a **receita oficial** de commits e merge para que cada release saia correta.

> Guias relacionados:
> - [Manual de deploy](./README.md) — o que acontece depois do merge na `main`: versões, imagens, Argo CD, migrações e backfill.
> - [commits.md](../conventions/commits.md) — padrão de branch e commit.

---

## A regra de ouro

> **O `release-please` lê o histórico de COMMITS (não os PRs) e atribui cada commit a um serviço pelos CAMINHOS DOS ARQUIVOS que ele altera — não pelo `scope` da mensagem.**

Dois fatos que decorrem disso:

1. O `scope` (`feat(lumia-backend): ...`) é só o **texto** da linha do `CHANGELOG.md`. Quem decide **em qual** `CHANGELOG.md`/`VERSION` a linha entra são os **arquivos** do commit.
2. A unidade que o release-please processa é o **commit**. Portanto **cada commit deve tocar exatamente um serviço.**

Consequência direta:

- Commit que toca **só** `services/lumia-backend/**` → entra **só** no changelog do `lumia-backend`. ✅
- Commit que toca `apps/lumia-frontend/**` **e** `services/lumia-backend/**` → entra no changelog dos **dois**, com o mesmo texto. ❌ (qualquer que seja o scope)

### Mapa de caminho → serviço

| Caminho no repo                       | Serviço (component)        |
| ------------------------------------- | -------------------------- |
| `apps/lumia-frontend/`                | `lumia-frontend`           |
| `apps/lumia-auth/`                    | `lumia-auth`               |
| `apps/lumia-landing-page/`            | `lumia-landing-page`       |
| `services/lumia-backend/`             | `lumia-backend`            |
| `services/lumia-document-processing/` | `lumia-document-processing`|
| `services/pagamentos-backend/`        | `pagamentos-backend`       |
| `services/iam-control-plane/`         | `iam-control-plane`        |
| `services/lumia-agents/`          | `lumia-agents`         |
| `runtimes/lumia-sandbox-manager-go/`  | `lumia-sandbox-manager`    |
| `runtimes/lumia-tool-runner-go/`      | `lumia-tool-runner`        |
| `runtimes/lumia-sandbox-exec/`        | `lumia-sandbox-exec`       |
| `infra/litellm/`                      | `litellm`                  |

A fonte desta tabela é `.github/release-please-config.json`. Arquivos fora desses caminhos (`docs/**`, o resto de `infra/**`, raiz do monorepo) e os gerenciados pelo release-please (`CHANGELOG.md`, `VERSION`, `.gitignore`, `.env*`) **não pertencem a nenhum serviço** e não geram changelog.

---

## A receita (padrão oficial do monorepo)

O fluxo de features aqui quase sempre **cruza vários serviços** (FE + BE) num **único PR**. Para que isso conviva com o roteamento-por-path do release-please, o padrão é:

### 1. Cada commit toca um serviço

A regra fundamental. Dentro de um PR você pode (e vai) ter vários commits; **cada commit deve mexer em um único serviço** e ser um conventional commit cujo `scope` é aquele serviço:

```
feat(lumia-backend): expõe endpoint de webhook de pagamento
feat(lumia-frontend): consome o endpoint de webhook
```

Nunca misture serviços no mesmo commit. Cure os commits localmente (`git rebase -i`) antes do PR: nada de `wip`/`fix typo` — cada commit vira (potencialmente) uma linha de changelog.

### 2. Um PR pode tocar vários serviços

Não precisa quebrar a feature em vários PRs. **1 PR coeso, N commits, cada commit de 1 serviço.** O release-please vai ler cada commit e rotear corretamente.

### 3. O título do PR é NÃO-convencional

Esta é a peça-chave que torna o merge commit seguro.

- O merge commit **herda o título do PR** (o GitHub obriga o título do PR a entrar no merge commit — não existe combinação que o deixe vazio).
- Se o título for **convencional** (`feat(...): ...`), o release-please o lê como um commit e o atribui a **todos** os arquivos do merge (multi-serviço) → **poluição**.
- Se o título for **não-convencional** (um rótulo livre), o merge commit **não vira changelog** — e só os commits individuais (cada um de 1 serviço) contam.

```
Título do PR:  Backbone realtime canônico + edge HTTP/2 (F9–F16)   ✅ (rótulo livre)
Título do PR:  feat(lumia-backend): backbone realtime               ❌ (convencional → polui)
```

> Os **commits** seguem conventional commits normalmente. Só o **título do PR** é livre. O CI valida isso.

### 4. Merge sempre via "Create a merge commit"

Tanto `feature → development` quanto `development → main` usam **merge commit** (squash e rebase estão desabilitados no repo — há um botão só).

- **Squash** colapsaria todos os commits do PR em um único commit multi-serviço → poluição.
- **Merge commit** preserva os commits individuais (cada um de 1 serviço → atribuição correta) e o merge commit em si é ignorado pelo release-please (título não-convencional).

### 5. Promote `development → main`

Mesma mecânica: **merge commit** com **título não-convencional** (ex.: `Promote development to main`).

### 6. Release PR

A PR `chore(release): release main` é aberta pelo bot. Um humano revisa `CHANGELOG.md`/`VERSION` e mergeia. Não edite o changelog nela, exceto para corrigir uma poluição (veja abaixo).

---

## Tabela de decisão rápida

| Situação                         | Merge            | Título do PR                         | Commits                          |
| -------------------------------- | ---------------- | ------------------------------------ | -------------------------------- |
| feature/fix/etc → `development`  | **Merge commit** | **não-convencional** (rótulo livre)  | conventional, **1 serviço cada** |
| promote `development → main`     | **Merge commit** | **não-convencional** (`Promote development to main`) | (os que vieram de development) |
| Release PR (`release-please`)    | **Merge commit** | `chore(release): release main` (do bot) | (gerados pelo bot)            |

---

## Por que não squash nem rebase?

- **Squash**: vira 1 commit com **todos** os arquivos do PR. Como nossas features são multi-serviço, esse único commit ficaria multi-serviço → poluição. (O squash da doc do release-please só é limpo quando 1 PR = 1 serviço, que não é o nosso caso.)
- **Rebase**: seria limpo (preserva commits, sem merge commit), mas reescreve SHAs, replica conflitos commit-a-commit e o botão de merge continuaria disponível para o promote (footgun não-checável). Optamos por **merge commit + título não-convencional**, que é igualmente limpo e **100% validável no CI**.

Os dois custos do merge commit — histórico não-linear e título de PR livre — são aceitáveis e desejados aqui.

---

## Estudo de caso (o bug que originou este padrão)

No release `0.3.0`, o `CHANGELOG.md` do **`lumia-frontend`** recebeu entradas rotuladas **`lumia-backend:`**. A causa: **merge commits cujo título de PR era convencional** e cujo diff cruzava vários serviços:

| Commit    | O que era                              | Arquivos tocados                            |
| --------- | -------------------------------------- | ------------------------------------------- |
| `137cab2` | merge `development → main` (promote)   | 262 frontend + 162 backend + 2 iam + 1 pgto |
| `90e7fb1` | merge de PR de feature → `development` | 105 backend + 51 frontend                   |
| `de9fae1` | merge de PR de feature → `development` | 79 backend + 21 frontend                    |

O release-please leu o **título convencional do PR** (que o merge commit herdou) e o atribuiu a todos os serviços tocados. A receita acima (**título de PR não-convencional + cada commit 1 serviço**) elimina exatamente isso.

---

## Como corrigir um changelog já poluído

Se uma Release PR aberta pelo bot trouxe entradas misturadas:

1. **Antes de mergear a Release PR**: edite os `CHANGELOG.md` afetados na branch `release-please--branches--main`, removendo as linhas que não pertencem àquele serviço. O release-please respeita edições manuais na Release PR.
2. Ajuste `VERSION`/`.release-please-manifest.json` se a remoção mudar o tipo de bump.
3. Mergeie a Release PR corrigida.

Corrija também a origem (a receita), não só o changelog final.

---

## Enforcement no CI

O workflow [`.github/workflows/conventions.yml`](../../../.github/workflows/conventions.yml) valida, em todo PR (exceto Release PRs do bot):

- **Título do PR é NÃO-convencional** — falha se começar como conventional commit (`type:` ou `type(scope):`).
- **Cada commit toca ≤ 1 serviço** — falha listando os commits que misturam serviços (`CHANGELOG.md`/`VERSION`/`.gitignore`/`.env*` não contam).

O **nome da branch não é validado** — o padrão `type/descricao-curta` é convenção cobrada em revisão.

> **Limite de plataforma:** repositório privado em org *free*, **sem branch protection / rulesets**. Os checks são **sinais (check vermelho)**, não travas de merge. A disciplina final é convenção + revisão. Se migrar para um plano com branch protection, exija o check `Conventions` como obrigatório para virar trava.

### Configuração de merge do repositório (aplicada)

| Setting                  | Valor   | Por quê                                       |
| ------------------------ | ------- | --------------------------------------------- |
| `allow_merge_commit`     | `true`  | único método (feature e promote)              |
| `allow_squash_merge`     | `false` | squash colapsaria multi-serviço → poluição    |
| `allow_rebase_merge`     | `false` | desnecessário; um botão só = inequívoco        |
| `delete_branch_on_merge` | `true`  | branches efêmeras somem após o merge          |
