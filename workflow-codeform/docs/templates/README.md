# templates

<small class="doc-updated">Última atualização: <!-- AAAA-MM-DD; muda a cada alteração do documento --></small>

Modelos para criar um documento novo. Copie o arquivo, renomeie conforme o padrão de [`../README.md`](../README.md)
e apague os comentários `<!-- -->` depois de preencher.

| Quero registrar | Modelo | Nome do arquivo novo | Fica em |
|---|---|---|---|
| Uma feature (a função dela hoje no sistema) | [`FEATURE.md`](FEATURE.md) | `README.md` | `features/<produto>/<conceito>/` |
| O desenho de uma iniciativa | [`contexto-do-projeto.md`](contexto-do-projeto.md) | `PROJECT_CONTEXT.md` | `sprints/<produto>/<n>-<nome-curto>/` |
| A ordem das sprints de uma iniciativa | [`visao-geral-das-sprints.md`](visao-geral-das-sprints.md) | `SPRINTS_OVERVIEW.md` | a pasta da iniciativa |
| Uma sprint | [`sprint.md`](sprint.md) | `SPRINT_NN_<TITULO>.md` | a pasta da iniciativa |
| Uma decisão de uma iniciativa | [`adr.md`](adr.md) | `ADR_NN_<TITULO>.md` | a pasta da iniciativa |
| O estudo de um problema antes de planejar | [`estudo.md`](estudo.md) | `ESTUDO_NN_<TITULO>.md` | a pasta da iniciativa |
| Uma decisão de engenharia que vale além de uma iniciativa | [`decisao.md`](decisao.md) | `NNNN-descricao.md` | `engenharia/decisoes/` |
| Um procedimento operacional | [`runbook.md`](runbook.md) | `<descricao>.md` | `runbooks/` |

Os modelos seguem as regras do repositório: o porquê de uma mudança fica no commit, no ADR ou na issue; o
documento diz o que vale hoje. Uma decisão ainda não tomada vira **issue**, não documento.
