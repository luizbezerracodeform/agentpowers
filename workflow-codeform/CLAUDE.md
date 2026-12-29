# CLAUDE.md

Behavioral guidelines to reduce common LLM coding mistakes. Merge with project-specific instructions as needed.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 0. ⛔ GCS bucket — NO destructive actions, EVER

**There is ONE GCS bucket shared by local dev, staging (homologação) AND production.** Anything you do to it
from your machine happens to production.

- **Never deliberately delete, create or update** objects in the bucket (nor the bucket itself, its IAM, CMEK,
  lifecycle or retention): no `gsutil rm/cp/mv/rsync`, no `gcloud storage rm/cp/mv/rsync/buckets update`, no
  scripts or SDK calls that write/delete, no "cleanup" of objects that look orphaned or test-only.
- **Never run tests, workers or scripts of local dev that write to the real bucket** (e.g. the dev
  `lumia-backend-worker`, `lumia-document-processing` with `DOCUMENT_PROCESSING_ARTIFACT_BUCKET`). Integration
  tests must use the isolated harness (`docker-compose.test.yml`, fake-gcs emulator).
- **Never enable `RECONCILE_ORPHANS_APPLY`** in any environment: the orphan collector uses its own environment's
  database as the root set, so it would treat the other environments' objects as orphans and delete them.
- Read-only inspection (`ls`, `stat`, `cat`) is fine. If a task seems to require a write, **stop and ask the
  user** — it is their decision, never yours.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

**Exception — comments in the file you touched.** §5 requires normalizing the comments of **every file
you edit**, in full — not only the lines in your diff. This does not contradict "touch only what you
must": the normalization is a **consequence of having touched the file**, never a sweep of its own. A
file you did **not** edit stays untouched — at most it is **reported**.

**Exception — lint auto-fixes.** `npm run lint` runs `eslint --fix` across the entire tree and may reformat files unrelated to your task (e.g., Prettier changes in neighboring tests). **Do not revert** these changes: they align the code with the repository standard and must **remain and be committed** (with your task or in a separate `style`/`chore` commit, depending on scope). The rule "every changed line traces to the request" does not apply to fixes produced by the mandatory lint tool.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

**Every response ends with a TL;DR** (2-3 lines, at the END, skills/commands included), in direct, literal, simple language — no ambiguous metaphor, no unexplained jargon.

## 5. Comments: absence is the default

**A comment is a line nobody compiles, no test protects, and every refactor leaves lying.** That is
why the default in this repository is **not to write a comment**. Every comment that survives is an
**exception that has to justify itself**. The operative question:

> Does this comment record a **why** the code is **incapable** of expressing — or does it describe the
> **what**/**how**, which the code already says?

### 5.1 Allowed — a closed list of six categories

| # | Category | What counts as legitimate content |
|---|---|---|
| 1 | **Implicit or non-obvious business rule** | *"the deadline is 5 days because Provimento X counts business days"* — the number does not reveal the source of the obligation. |
| 2 | **Non-obvious decision with a rejected alternative** | *"does not use `findMany` here: the partial index only serves a query with `orgId` first (ADR-0009)"*. It **points at** the ADR/sprint; it does not reproduce it. |
| 3 | **Warning about a non-local consequence** | *"the order of these `await`s is part of the Temporal history: changing it breaks deterministic replay"* — the damage happens outside the file, and the local reader has no way to infer it. |
| 4 | **Public contract (TSDoc/GoDoc)** | What the member **means** to someone consuming it from outside the module: unit, valid range, what `null` means. It describes the **current contract**, never its history. |
| 5 | **Reference to an external source** | RFC, statute, formula, upstream bug with a link. This includes the justification for every `eslint-disable`/`@ts-expect-error` — without the reason, it is a silent workaround. |
| 6 | **Traceable marker** | `TODO(LDD-123):` with an identifier that exists. A `TODO` with no trace is litter, not a marker. |

Outside those six: **delete it**.

### 5.2 Forbidden — named, because this is what actually shows up

| ✗ | Anti-pattern | Why it goes |
|---|---|---|
| 1 | **Inline changelog** — *"there used to be a `status` here and it left in LDD-452"*, *"it used to be X"*, *"died in sprint Y"*, *"no longer exists"* | The file starts carrying the **history of the change** instead of the **current state**. Whoever reads it today does not need the previous state; whoever does need it has `git log`, the commit body and the ADR — which neither rot nor take up screen. **This is the dominant defect of this repository.** |
| 2 | **Paraphrase of the code** — `// increments the counter` | Cost without information. |
| 3 | **Decorative banner and separator** — `═══ SECTION ═══`, `// ---- helpers ----` | If the file needs a visual index, it is too big: split it. |
| 4 | **Commented-out code** | `git` already keeps it. Commented-out code is permanent ambiguity. |
| 5 | **A comment that rescues a bad name** | Rename. `// here "d" is the document` is a rename request. |
| 6 | **Stale comment** | Worse than absence: it lies with authority. If it does not survive your change, it leaves with it. |
| 7 | **The address of whoever verifies the rule** — *"guard `foo.grep.spec.ts` rejects this"*, *"asserted in `bar.spec.ts`* | Cite the **rule**, never the file that enforces it. The filename rots (measured: 3 production files kept a name renamed 4 initiatives earlier) and the reader loses nothing — `git grep` answers "where" better and always correctly. A cross-service guard rejects any production comment naming a `*.spec.ts`/`*.test.ts`. This does **not** cover an address that is the rule's own content (*"the source is file X in the other service"*). |

### 5.3 The narrative is not discarded — it is re-addressed

Nothing anti-pattern #1 writes is worthless; it is in the **wrong file**. The three canonical
destinations already exist and keep it better:

| The narrative is… | Destination |
|---|---|
| Why **this** change was made | **The commit body** — this repo's convention already demands "focus on the *why*, not the *what*". |
| A structural decision governing several changes | An **ADR** in `docs/sprints/<Initiative>/` |
| What the sprint changed and why | The initiative's **`PROJECT_CONTEXT.md` / `SPRINT_NN_*.md`** |

When deleting a changelog comment, **check that its reason is already in one of those three**. If it
is not, that is where it goes — not back into the file.

### 5.4 Budget — the measurable signal, by FILE CATEGORY

The budget is not one number, because a domain file and an implementation file carry different things. A
domain/contract file carries the **decision**; an implementation or test file carries **mechanics**, and
dense prose there is almost always paraphrase or changelog. One ceiling for both pushes them the same way,
and the measured result was the worst one: the rule became dead letter instead of practice. Rationale:
`docs/sprints/_legacy/lumia-docs/Lumia-Workspace-Compute-Attachment-Is-The-Subject/ADR_01_A_HIERARQUIA_DOS_MECANISMOS_DE_GARANTIA.md`.

| Category | Block | Density | Banner |
|---|---|---|---|
| `1-domain/**`, `**/contracts/**`, shared-kernel VOs | ≤ **10** lines, and **above 5 it requires a link** to the ADR/sprint | no fixed ceiling; every block justifies itself by the six categories | allowed as an index when the file has 3+ conceptual sections |
| implementation (`2-application/`, `3-interface-adapters/`, `4-infrastructure/`) | ≤ **5** lines | ≤ **10%** | forbidden |
| test, grep-guard included | ≤ **5** lines | ≤ **10%** | forbidden |

⚠️ **The block ceiling counts PROSE**, not delimiters: `/**`, `*/` and blank `*` separators do not count.
Counting them would make the rule reward `//` over TSDoc — the opposite of what it wants.

⚠️ **Density only applies from 100 lines up.** In a small file it is arithmetically unreachable: three
public functions with four lines of contract each already exceed 10% in a 50-line file, without any of them
being superfluous. Below the floor, only the **block ceiling** governs — that is the number that actually
measures too much prose.

⚠️ **The domain ceiling is not a licence.** It comes with the link obligation: the long argument lives in
the ADR, and the file keeps the sentence the local reader needs plus the address where it was decided.

⚠️ **A grep-guard is a test, not a document.** It states *what* it asserts and *why that hurts*; the
*rationale of the rule itself* belongs in the ADR.

Measure: `grep -cE '^\s*(//|\*|/\*)' <file>` against `wc -l < <file>`.

### 5.5 Opportunity — file touched, whole file

- **A new file is born to the standard.** No exceptions, no "I'll clean it up later".
- **A file the task edits:** normalize the comments of the **whole file**, not just the diff lines. You
  have already read the whole file (§5.6); what you read, you fix.
- **A file the task does not edit:** **do not touch it.** Report the `path` plus its density when
  closing and move on — whether it becomes a task is the user's call.

That boundary is what keeps this rule from becoming an unbounded cleanup, and it is what reconciles
this section with §3.

### 5.6 Reading files

To gather context, always read the **entire file**. Do not base decisions on isolated excerpts.

---

**These guidelines are working if:** fewer unnecessary changes in diffs, fewer rewrites due to overcomplication, and clarifying questions come before implementation rather than after mistakes.

This file describes the **Conventional Commits** and **Conventional Branch** rules adopted by the repository. The rules are aligned with the release-please configuration in [.github/release-please-config.json](.github/release-please-config.json) and the workflow described in [CONTRIBUTING.md](CONTRIBUTING.md).

# Lumia Monorepo — Commit and Branch Conventions

This file describes the **Conventional Commits** and **Conventional Branch** rules adopted by the repository. The rules are aligned with the release-please configuration in [.github/release-please-config.json](.github/release-please-config.json) and the workflow described in [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Conventional Commits

### Format

```
<type>(<scope>): <description>

[optional body, explaining the "why"]

[optional footer: BREAKING CHANGE / Refs / Co-Authored-By]
```

- **type**: required, lowercase, from the list below.
- **scope**: required when the change belongs to a versioned package (see "Scopes"). It may be omitted for cross-cutting changes (e.g., the monorepo root).
- **description**: imperative, lowercase, no final period, ≤ 72 characters.
- **body**: focus on the *why*, not the *what*. The diff already shows what changed.

### Accepted Types and Their Effect on release-please

| Type       | Version bump                                  | Appears in CHANGELOG    |
| ---------- | --------------------------------------------- | ----------------------- |
| `feat`     | minor (`0.X.0`)                               | **Features**            |
| `fix`      | patch (`0.0.X`)                               | **Bug Fixes**           |
| `perf`     | patch                                         | **Performance**         |
| `revert`   | patch                                         | **Reverts**             |
| `refactor` | none                                          | **Code Refactoring**    |
| `build`    | none                                          | **Build System**        |
| `ci`       | none                                          | hidden                  |
| `docs`     | none                                          | hidden                  |
| `test`     | none                                          | hidden                  |
| `chore`    | none                                          | hidden (**Maintenance**) |
| `style`    | none                                          | hidden                  |

**Breaking changes**: `!` suffix on the type/scope (e.g., `feat!:` or `feat(lumia-backend)!:`) **or** the `BREAKING CHANGE: <description>` footer.

> While packages are at `0.x`, release-please operates with `bump-minor-pre-major: true`: a breaking change bumps **minor** (`0.X.0`), not major. Major is used only after the first `1.0.0`.

### How to Choose the Type

The rule of thumb: the type describes **what was changed**, not **who detected the problem**.

- `fix:` — fixes a bug that affects observable behavior in production.
- `refactor:` — reorganizes code without changing external behavior (e.g., cleaning up lint, extracting a function, renaming an internal item).
- `ci:` — changes pipeline files (`.github/workflows/**`, runner configs). Do not use it for "code that lint complained about."
- `build:` — changes the build system, packaging scripts, or production dependencies.
- `chore:` — maintenance with no impact on product code (dev dependency bumps, local tooling adjustments).
- `docs:` — documentation only (`*.md`, comments, READMEs).
- `test:` — adds or adjusts tests without changing production code.
- `perf:` — a demonstrated performance improvement (do not use it for speculative micro-optimizations).
- `revert:` — undoes a previous commit; cite the reverted SHA in the body.

If you hesitate between `fix` and `refactor`: can the end user perceive the difference? Yes → `fix`. No → `refactor`.

### Scopes

Use the package `component` specified in [.github/release-please-config.json](.github/release-please-config.json):

- `lumia-auth`
- `lumia-frontend`
- `lumia-landing-page`
- `iam-control-plane`
- `lumia-backend`
- `lumia-agents`
- `lumia-document-processing`
- `pagamentos-backend`
- `lumia-sandbox-manager`
- `lumia-tool-runner`
- `lumia-sandbox-exec`
- `litellm`

For changes outside a versioned package, use a scope that describes the area:

- `infra`, `infra/dev-host`, `infra/k8s`
- `docs`, `docs/sprints`
- `tools`, `scripts`
- `monorepo` (root configs: `package.json`, `tsconfig.base.json`, etc.)
- `.github` or `ci` (GitHub Actions workflows and configs)

Each **commit** must affect **a single package**. release-please decides which `VERSION`/`CHANGELOG.md` to update from the **paths of the changed files** — **not** from the `scope`. The scope is only the label used in changelog text. A commit that touches two packages pollutes both changelogs, regardless of scope. A **PR may touch multiple packages** (multiple commits, each affecting one package). Details: [docs/engenharia/deploy/release-please.md](docs/engenharia/deploy/release-please.md).

### Examples

```
feat(lumia-frontend): add work type selector to board header

fix(lumia-backend): handle null workflowId on issue migration

refactor(lumia-frontend/work-management): respect rules-of-hooks in WorkTypeSelector

docs(monorepo): document conventional commit rules

ci: pin actions/checkout to v4

chore(monorepo): bump pnpm to 9.12.0

feat(lumia-backend)!: rename WorkItem.status → WorkItem.statusKey

BREAKING CHANGE: clients must migrate queries that filter by status.
```

### Attribution

Commits generated via Claude Code must retain the trailer:

```
Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## Conventional Branch

> **Status:** the branch name is **not validated in CI** —
> [.github/workflows/conventions.yml](.github/workflows/conventions.yml) checks only the PR title and the
> "one service per commit" rule. The pattern below is a team convention, upheld in review.

### Format

```
<type>/<n>-<short-name>
```

- **type**: the **same** types as conventional commits (list below) — in **short** form.
- **n**: the number of the origin issue, without leading zeros (issue #722 → `feat/722-model-cost-awareness`).
  The number ties issue, branch and initiative folder (`docs/sprints/<product>/<n>-<short-name>/`).
- **short-name**: kebab-case, ≤ 50 characters — **only** lowercase letters, digits, and `-`. **Avoid periods**
  (`bump-pnpm-9.12` → `bump-pnpm-9-12`).
- **No issue, no number.** Work without an issue is the exception: create the issue first (`/issue`)
  and use its number.

There is **no scope segment** in the branch name. Service attribution lives in the **commits** — which is what
release-please reads (by file path). A branch that spans more than one service needs no special treatment.

### Accepted Types (Branch)

`feat` · `fix` · `docs` · `test` · `refactor` · `perf` · `build` · `ci` · `chore` · `revert`

The same list as commit types — **without** `style` (not used in branches) and **without** long
forms. An urgent fix is `fix/...` (the urgency belongs to the *workflow*, not the name).

### Workflow

According to [CONTRIBUTING.md](CONTRIBUTING.md):

```
<type>/<n>-<short-name>  →  development  →  main
```

- Work branches are created from `development`.
- The PR target is `development`. Promotion to production is a `development → main` PR.
- An **urgent fix** is the workflow exception: it may branch directly from `main` and return via a PR to `main`,
  followed by a merge-back into `development`. The name remains `fix/<n>-<short-name>` — there is no
  `hotfix/` prefix.
- Ephemeral branches must be deleted after merging.

### Examples

```
feat/722-model-cost-awareness
feat/1234-board-filters
fix/801-issue-migration-null-workflow
fix/815-token-refresh-race
refactor/790-work-field-identity
chore/760-bump-pnpm-9-12
docs/767-reorganizar-documentacao
ci/749-pin-actions-checkout
```

### Anti-patterns

- **Long forms**: `feature/...`, `bugfix/...`, `hotfix/...` — use `feat/`, `fix/`.
- A **scope segment** in the middle (`feat/lumia-backend/board-filters`) — the scope belongs to the commit, not the branch.
- A branch without the issue number (`feat/board-filters`).
- `wip/...`, `temp/...`, `test-branch` (no type or vague description).
- The author's name as a prefix (`gui/...`) — the author is commit metadata, not branch metadata.
- Uppercase letters, spaces, snake_case, camelCase, `_`, or a period in the description.

---

## Merge Policy (Feeds release-please)

release-please reads **commits** and routes by **file path**. The standard (Model B2):

```
feature  --MERGE COMMIT-->  development  --MERGE COMMIT-->  main
   (each commit = 1 service; non-conventional PR title)
```

- **Each commit touches one service** and is conventional (`type(scope): ...`, scope = the service). This is what release-please reads.
- **One PR may touch multiple services** (N commits, each affecting one service). The feature does not need to be split.
- **The PR title is NON-conventional** (free-form label, e.g., `Backbone realtime F9–F16`). The merge commit inherits the PR title; if it were conventional, it would become a multi-service changelog entry. The **commits** are conventional; the **PR title** is not.
- **Always merge via "Create a merge commit"** (squash and rebase are disabled in the repository). The same applies to features and promotions.
- **Promote `development → main`**: merge commit + non-conventional title (`Promote development to main`).

Complete guide: [docs/engenharia/deploy/release-please.md](docs/engenharia/deploy/release-please.md).

> Platform limitation: private repository in a *free* organization (without branch protection/rulesets). Only the **merge commit** method is enabled (squash and rebase OFF). Enforcement is through CI ([.github/workflows/conventions.yml](.github/workflows/conventions.yml)) + review.

---

## Delivering an Issue

Every delivery starts from an issue. Follow these steps so issue, branch, folder and documentation line up:

1. **Issue.** Title `[<PREFIX>] <description in Portuguese>`; the prefix is the product (see "Issues and Board"). No issue yet:
   create it first (`/issue`).
2. **Branch.** `<type>/<n>-<short-name>` from `development` (see "Conventional Branch"), with `<n>` = the issue number.
3. **Initiative folder** — only when the work is large enough to need a plan (`/codeform:brainstorm` → `/codeform:plan`):
   `docs/sprints/<product>/<n>-<short-name>/`, straight under the product, no service or module subfolders.
   `<product>` comes from the prefix: `lumia-work` (`[LW]`), `lumia-chat` (`[LC]`), `lumia-docs` (`[LD]`), `platform` (`[PLT]`), `billing`
   (`[BILL]`); observability has its own folder, `observability/`.
4. **Feature document, in the same delivery.** If the change creates, alters or fixes a feature (a module under
   `services/*/src/modules/` or `apps/*/src/modules/`), create or update `docs/features/<product>/<concept>/README.md` from
   `docs/templates/FEATURE.md`:
   - **New feature or module without a document:** create it with the sections of the template.
   - **Existing document:** update *Última atualização* (the line right below the title); fix any section the change made false (*Função no sistema hoje*, *O que dá para fazer hoje*, *Como se encaixa com as outras features*).
   - It goes in its **own commit** (`docs(docs): ...`), because the file lives in `docs/` and each commit touches one package.
   - A change with no feature behind it (pure `docs`, `ci`, `chore`, infra) says "does not apply" in the PR instead.
5. **Decisions not yet taken** go to a GitHub issue, never into code comments (see "Documentation").

---

## Checklist Before Opening a PR

- [ ] The versioned hooks are active in this clone (`git config core.hooksPath .githooks`, once per clone; worktrees share
  it). `pre-commit` rejects a commit that touches two services; `pre-push` re-applies the commit conventions and runs the
  `check:static` of every service the pushed commits touch — the same script the service's CI calls.
- [ ] Branch follows `<type>/<n>-<short-name>` (short type: `feat`, `fix`, …; `<n>` = issue number) and is based on `development` (except an urgent fix based on `main`). Convention only — not validated in CI.
- [ ] **Each commit touches one service** and follows lowercase `<type>(<scope>): <description>`, ≤ 72 chars (scope = that commit's service).
- [ ] **The PR title is NON-conventional** (free-form label; do not use `type(scope): ...` in the PR title).
- [ ] The feature document in `docs/features/<product>/<concept>/README.md` is created or updated for the feature this PR touches (own commit), or the PR says it does not apply.
- [ ] Merge via **"Create a merge commit"** (squash/rebase disabled).
- [ ] The breaking change is marked with `!` or the `BREAKING CHANGE:` footer (in the commit).
- [ ] `Co-Authored-By: Claude` is present in AI-generated commits.
- [ ] No `wip`, `fixup`, `squash this`, etc. commits — squash/rebase before requesting review.

---

## Issues and Board

Issues are created from the forms in [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/) (blank issues are
disabled), by `gh issue create` or by the `issue` command (`/issue`). **Title:** `[<PREFIX>] <description in Portuguese>`
(up to 72 characters, no trailing period), where the prefix is the **product** — `[LW]` Lumia Work, `[LC]` Lumia Chat, `[LD]` Lumia Docs, `[PLT]` Plataforma (what crosses the products), `[BILL]` billing — never the type
(the type lives in the label). **The prefix is mandatory** (the Bash guard rejects a title without it): when the
product is not clear, ask the user and bring a recommended prefix with the reason. A sub-issue (`historia.yml`) copies the parent's prefix. `[DOC]` is not an official
prefix (open decision); #767 uses it because it is a documentation issue. Full rule:
[docs/engenharia/conventions/issues.md](docs/engenharia/conventions/issues.md#título-da-issue).

Every issue lives on the **Lumia Monorepo Board** (GitHub Projects #4, owner `codeformdev`, project id
`PVT_kwDODJ6A0M4BjLj7`). GitHub adds the item by itself with Status `Backlog` and leaves the other fields empty:
**always fill `Status`, `Size`, `Estimate` and `Priority`** right after creating the issue. The `.yml` forms cannot
write board fields and `gh issue create` does not render them, so this is a post-creation step. Item id of an issue:
`gh api graphql -f query='query{repository(owner:"codeformdev",name:"lumia-monorepo"){issue(number:N){projectItems(first:1){nodes{id}}}}}' -q '.data.repository.issue.projectItems.nodes[0].id'`
(empty → wait a few seconds, or `gh project item-add 4 --owner codeformdev --url <issue-url>`).

| Field | field-id | options |
|---|---|---|
| Size | `PVTSSF_lADODJ6A0M4BjLj7zhiA42M` | XS `6c6483d2` · S `f784b110` · M `7515a9f1` · L `817d0097` · XL `db339eb2` |
| Priority | `PVTSSF_lADODJ6A0M4BjLj7zhmeeY4` | P0 `95d404f7` · P1 `aaa6403d` · P2 `582e49ce` · P3 `08b0fe8a` |
| Estimate | `PVTF_lADODJ6A0M4BjLj7zhiA42Q` | number (`--number`) |
| Status | `PVTSSF_lADODJ6A0M4BjLj7zhiA4sA` | Backlog `05bb6a42` |
| Branch (flag) | `PVTSSF_lADODJ6A0M4BjLj7zhok4Tc` | set `5aedfd9d` — mark when the branch is created from the issue |

- Fill with `gh project item-edit --id <item> --project-id <project id> --field-id <field-id> --single-select-option-id <option>`
  (Estimate: `--number <n>`). Ids come from `gh project field-list 4 --owner codeformdev --format json`; on a
  missing id, reread the list. In zsh, keep the `-q` argument quoted.
- Derive `Size`, `Estimate` and `Priority` **from the study, not from a guess**, using the only criterion, in
  [docs/engenharia/conventions/issues.md](docs/engenharia/conventions/issues.md#board-do-projeto-lumia-monorepo-board).
- Show the user the title, the derived values and the one-line justification, and wait for confirmation before
  creating. After creating, re-read the item (GraphQL `fieldValues`) and report the values actually saved.
- **Sub-issues** (one per story, created by `/codeform:plan` and linked to the parent through
  `gh api repos/{owner}/{repo}/issues/<parent>/sub_issues`) carry the **`sub-issue` label in addition to the type
  label** (`enhancement` for `feat`, etc. — see [docs/engenharia/conventions/issues.md](docs/engenharia/conventions/issues.md#labels)).
  Apply both at creation (`gh issue create --label <type> --label sub-issue`) or right after
  (`gh issue edit <n> --add-label sub-issue`).
- **Sub-issues do not stay on the board** (only the parent does). The "Auto-add to project" workflow adds every
  new issue, so right after creating and linking a sub-issue, remove its item:
  `gh project item-delete 4 --owner codeformdev --id <item>` (empty item id → wait and retry), do not fill
  Size/Estimate/Priority, and reread the board to confirm no sub-issue appears.
- **Opening a PR moves the parent card to `In Review`.** Right after the PR exists (`/codeform:release` step 16g;
  `/sprint:ci-check` item 18 does it only if the PR already exists), set `Status` to `In Review` on the parent issue's
  item (sub-issues are not on the board). Look up the `Status` field id and the `In Review` option id by name in
  `gh project field-list 4 --owner codeformdev --format json` — the option ids change, never copy them from memory — then
  re-read `fieldValues` and report the saved value. No origin issue → skip and say so.

---

## Tests

There are three categories, not two. The distinction is based on the **test double** the test uses, not its size.

- **Unit** (`__tests__/unit/`): no external I/O. `npm run test:unit` (backend) / `npx jest` (frontend). Includes regression grep guards (`*.grep.spec.ts`).
- **Workflow** (`__tests__/workflow/`): **Temporal** workflow logic, with `TestWorkflowEnvironment.createTimeSkipping()` and **mocked activities**, plus the determinism guard (`Worker.runReplayHistories`) against **real** history. `npm run test:workflow`.
  The time-skipping test server **is not an external system dependency** — it is the *test double for the Temporal service*, published by the vendor (morally equivalent to an in-memory database). It spawns a local process and therefore **does not** belong in `unit/`; it also **does not** belong in `integration/`, because it does not use Postgres or Redis. The binary is **version-pinned**, with one owner per service: `src/test-setup/temporal-test-environment.ts` (`createWorkflowTestEnvironment()`). **Never** call `TestWorkflowEnvironment.createTimeSkipping()` directly — without `executable`, the SDK resolves the version through a network request, with a 24-hour cache, and the binary changes automatically: a failing replay then has two possible causes. The cache lives in `~/.cache/temporal-test-server` (outside the worktree, which `actions/checkout` cleans), with the version in the filename; only the first run of each version accesses the network.
  Complete rationale: [ADR-01/D23 of the Temporal initiative](docs/sprints/_legacy/platform/Document-Processing-Temporal-Orchestration-Enterprise/ADR_01_TEMPORAL_ORCHESTRATION_OF_DOCUMENT_PROCESSING.md#d23--a-taxonomia-de-testes-tem-três-categorias-não-duas).
- **Real tests** (integration/e2e, `__tests__/integration/` and `__tests__/e2e/`): require **real Postgres + Redis**. The harness **varies by service** — check `package.json` first:
  - **`lumia-backend`**: `npm run test:integration:docker` / `npm run test:security:docker` (each run is its own Compose project from `docker-compose.test.yml`, with no host ports; Jest runs in the `tests` service, on the service's `dev` image, then the project is torn down). Subset: `./scripts/test-integration.sh <paths>`. Unit tests in the same runtime: `docker compose -f docker-compose.test.yml run --rm --no-deps tests npm run test:unit -- --maxWorkers=2 <paths>`. The suite is hermetic: `jest.setup.ts` loads only `.env.test`, whose hosts exist only inside the harness, and refuses a `DATABASE_URL` whose database does not end in `_test`.
  - **`lumia-document-processing`**: `test:integration:docker` **does not exist**. Use `npm run test:integration`, which runs against the dev infrastructure already running — the test helper (`__tests__/helpers/processing-prisma-test.helper.ts`) converts the `postgres` host to `127.0.0.1` when the process is outside the container, and each suite provisions and tears down its own database.
- **Static check:** a service whose CI checks more than lint and tests declares it once, as `npm run check:static` in its
  `package.json` (the backend's runs the guards and `knip` in both modes); the CI's `extra_check_command` calls that script
  and nothing else. Run it before calling a delivery done: lint, typecheck and tests do not catch the dead exports `knip`
  rejects.
- **Runner caution:** the scripts invoke `node --experimental-vm-modules ./node_modules/jest/bin/jest.js`. Calling `npx jest` directly breaks native ESM dependency loading (mupdf, for example) with `Cannot use import statement outside a module` — and the error appears disguised as a failure in the code under test.
- Complete guide (categories, variables, port conflicts, seed/stub/cleanup best practices): [`docs/engenharia/ambientes/execucao-de-testes.md`](docs/engenharia/ambientes/execucao-de-testes.md).

---

## Documentation (`docs/`)

Before creating a folder or file under `docs/`, follow [`docs/README.md`](docs/README.md): where each kind of
document goes and the naming standard. In short:

- **Folders:** lowercase kebab-case (`implantacao-cartorio`). A new initiative folder is
  `docs/sprints/<product>/<n>-<short-name>/` (`<n>` = issue number; see "Delivering an Issue"); finished and old initiatives live
  in `docs/sprints/_legacy/<product>/`, and existing initiative folders are not renamed.
- **Where each kind of document goes:** engineering rules in `docs/engenharia/`, feature documents in
  `docs/features/<product>/<concept>/README.md`, decisions already taken in `docs/engenharia/decisoes/`.
- **Files:** lowercase kebab-case outside `sprints/` (numbered registries: `NNNN-descricao.md`); UPPER_SNAKE inside
  an initiative (`PROJECT_CONTEXT.md`, `SPRINT_NN_*.md`, `ADR_NN_*.md`, `ESTUDO_NN_*.md`).
- **No accents, spaces, or periods** besides the extension. **Portuguese** names, unless the folder already has
  another language (e.g. `docs/engenharia/decisoes/`).
- **Last update date:** every document under `docs/` carries `<small class="doc-updated">Última atualização: AAAA-MM-DD</small>` right below its title, and whoever edits the content updates the date in the same change. Sprint documents written before this rule are not retrofitted; new ones come from the templates, which already have the line.
- **A decision not yet taken** goes to a GitHub **issue**, never into code comments or a sprint that does not own it.
- The standard applies to **new** names. Do not rename existing ones as a side effect; renaming is its own task.

---

## Canonical Boundaries Between Modules (Do NOT Create Parallel Paths)

When a module needs to **act on another module's domain**, **always** use the boundary published by that module. **Never** import another module's repository, internal service, or entity, perform a deep import, or reimplement its logic. Each module owns its domain; communication happens only through the canonical boundary. Dependencies are always **unidirectional** (the consumed module does not know its consumer).

### `work-management` — Canonical Boundary (Most Commonly Used)

- **Cross-module transactional writes:** `WorkManagementTransactionalCanonicalBoundary`
  - Contract: [`services/lumia-backend/src/modules/work-management/2-application/contracts/work-management-transactional-canonical-boundary.contract.ts`](services/lumia-backend/src/modules/work-management/2-application/contracts/work-management-transactional-canonical-boundary.contract.ts)
  - Service: `…/4-infrastructure/services/work-management-transactional-canonical-boundary.service.ts`
  - Exported DI token: `WORK_MANAGEMENT_TOKENS.TRANSACTIONAL_CANONICAL_BOUNDARY_SERVICE`
  - Usage (inside the same transaction): the caller opens the transaction through the `UnitOfWorkContract` (`unitOfWork.run((scope) => …)`, or `runWriteForResult`) and calls `boundaryService.within(scope).createWorkItem(…)`, `.addWorkItemComment(…)`, …; commit and rollback belong to the caller, and the commit drains the realtime. **The caller chooses the emission:** `realtimeEmission: 'SILENT'` for bulk import (living reference: `import-wizard`), and `NORMAL` when the item must notify and fire the space's automations (living reference: `service-desk`, through `createWorkItemWithFields`). `SILENT` skips the outbox, so no automation runs for that item.
- **Running inside another module's transaction:** `ScopedUnitOfWork` (shared kernel, `shared/database`) binds a `UnitOfWorkContract` to the caller's scope, so the use cases call `run` and join that transaction without knowing it; `within(scope)` builds the boundary's use cases this way.
- **Cross-module reads:** use cases **exported by class** in `workManagementPublicExports` (e.g., `GetWorkItemReferenceUseCase`). Inject by class; do not access repositories.
- **PrismaClient is a singleton and `@Global`** (`DATABASE_TOKENS.PRISMA_CLIENT`, in `modules/shared/database`) — the same transaction crosses module boundaries.

### Shared Kernel (`modules/shared`)

Cross-cutting primitives **already exist** — reuse them; do not recreate them: `Result` (`shared/result`), `LoggerContract` (`shared/logger`, token `LOGGER_TOKENS.LOGGER`), PrismaClient, Redis, Throttler (`@nestjs/throttler`), Realtime/SSE.

### Rule

Before "fetching/creating/updating something from another module": look for its published boundary/token. If a capability is missing, **extend the owning module's boundary** (it is the source of truth) — do not create a shortcut in the consumer. Enforcement: grep guards (`*.grep.spec.ts`) ensure the absence of deep imports and reverse dependencies.
