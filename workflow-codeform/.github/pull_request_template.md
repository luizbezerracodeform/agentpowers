## O que mudou

-

## Convencoes

- Branch: `<tipo>/<n>-<nome-curto>`, `<n>` = numero da issue (ex.: `feat/722-model-cost-awareness`)
- **Titulo do PR: NAO-convencional** (rotulo livre, ex.: "Eventos de billing (backend + UI)")
- **Commits: conventional, 1 servico cada** (ex.: `feat(lumia-backend): adiciona eventos de billing`)

> **Merge:** sempre **"Create a merge commit"** (squash/rebase desabilitados). O merge commit herda o titulo do PR — por isso ele e nao-convencional. O release-please le os **commits** (cada um de 1 servico). Detalhes: `docs/engenharia/deploy/release-please.md`.

## Servicos afetados

- [ ] `apps/lumia-frontend`
- [ ] `apps/lumia-auth`
- [ ] `apps/lumia-landing-page`
- [ ] `services/lumia-backend`
- [ ] `services/lumia-document-processing`
- [ ] `services/pagamentos-backend`
- [ ] `services/iam-control-plane`
- [ ] `services/lumia-agents`
- [ ] `runtimes/lumia-data-plane-go`
- [ ] `runtimes/lumia-sandbox-manager-go`
- [ ] `runtimes/lumia-tool-runner-go`
- [ ] `docs/`
- [ ] `infra/codeform-infra`

## Checklist

- [ ] Estou abrindo PR para a branch correta.
- [ ] A branch segue `<tipo>/<n>-<nome-curto>` (`<n>` = numero da issue).
- [ ] **O titulo do PR e NAO-convencional** (rotulo livre).
- [ ] **Cada commit toca 1 servico** e e conventional (`type(scope): ...`).
- [ ] Merge sera via **"Create a merge commit"**.
- [ ] Se o destino for `main`, este PR representa uma promocao planejada para deploy.
- [ ] Rodei ou acompanhei os checks relevantes.
- [ ] Criei ou atualizei o documento da feature em `docs/features/<produto>/<conceito>/` (data de última atualização; modelo em `docs/templates/FEATURE.md`), ou nao se aplica.
- [ ] Verifiquei se ha impacto em variaveis, secrets, banco, migracoes ou GitOps.

## Deploy

- [ ] Nao se aplica.
- [ ] Sera publicado por Release PR do `release-please`.
- [ ] Redeploy manual via workflow `deploy-*`.

Observacoes:

-
