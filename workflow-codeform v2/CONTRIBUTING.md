# Contribuindo no Lumia Monorepo

## Branches

- `development`: branch de integração do time. Todo trabalho sai dela e volta para ela.
- `main`: base das versões. Um merge na `main` faz o release-please avaliar se há versão nova de algum serviço.

Não faça push direto na `main`.

## Fluxo

```txt
<tipo>/<n>-<nome-curto>  ->  development  ->  main
```

1. Crie uma branch curta a partir de `development`, no padrão `<tipo>/<n>-<nome-curto>`, onde `<n>` é o número da issue (`feat/722-model-cost-awareness`). Sem issue, não há número: crie a issue antes (`/issue`).
2. Abra PR para `development`. Uma PR pode tocar vários serviços, desde que **cada commit toque um só**.
3. Aguarde CI e revisão. Faça o merge com **Create a merge commit**.
4. Para publicar uma versão, abra PR de `development` para `main` (`Promote development to main`).

O merge na `main` **não** faz deploy. Ele faz o release-please abrir uma PR de release; o merge dessa PR cria as tags
`<serviço>/vX.Y.Z`, e cada tag dispara o workflow `deploy-<serviço>.yml` do serviço.

## Commits e merge

O `release-please` lê os **commits** e decide o changelog de cada serviço pelos **caminhos dos arquivos** de cada
commit. Por isso:

- **Cada commit toca um serviço** e segue conventional commits (`type(scope): descrição`). O CI falha se um commit
  mistura serviços.
- **O título da PR é livre, não convencional** (por exemplo, "Backbone realtime F9-F16"). O merge commit herda o
  título, e um título convencional viraria changelog em vários serviços. O CI falha se o título for convencional.
- **Merge sempre com "Create a merge commit"**. Squash e rebase estão desabilitados.

Regra completa: [docs/engenharia/deploy/release-please.md](docs/engenharia/deploy/release-please.md).

## Deploy

Tudo o que acontece depois do merge na `main` (versões, imagens, repositório `k8s-server`, Argo CD, migrações,
backfill e backup) está no [manual de deploy](docs/engenharia/deploy/README.md).

## Repositórios antigos

Os repositórios antigos ficam apenas como referência histórica. Novas mudanças acontecem neste monorepo.
