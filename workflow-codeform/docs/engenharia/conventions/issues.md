# Issues no GitHub

<small class="doc-updated">Última atualização: 2026-12-21</small>

Este guia define o padrão para criação e gestão de issues no monorepo Lumia, e explica como referenciar e fechar issues corretamente em commits e PRs.

---

## Por que padronizar issues?

Issues bem escritas reduzem o custo de comunicação da equipe. Quando uma issue está clara, o desenvolvedor que a pegar sabe exatamente o que precisa ser feito, em qual serviço, e como verificar que concluiu. Quando issues são ligadas a commits e PRs via palavras-chave, o GitHub fecha automaticamente a issue no momento certo — sem esforço manual.

---

## Tipos de issue

Existem três templates disponíveis no repositório. Escolha o que se encaixa no trabalho:

| Template       | Usar quando                                                                  | Label padrão  |
| -------------- | ---------------------------------------------------------------------------- | ------------- |
| **Bug Report** | Algo está quebrando ou se comportando de forma errada                        | `bug`         |
| **Feature Request** | Proposta de nova funcionalidade ou melhoria visível ao usuário          | `enhancement` |
| **Task / Chore** | Trabalho técnico interno: refactor, build, ci, docs, testes, manutenção  | `task`        |

---

## Título da issue

O título é a primeira coisa que todos lêem. A regra é uma só:

```
[PREFIXO] frase em português
```

O prefixo diz **de qual produto** é a issue. O tipo (bug, melhoria, tarefa) **não vai no título**: fica só na label.

| Prefixo | Produto     | O que cobre                                                                       |
| ------- | ----------- | --------------------------------------------------------------------------------- |
| `[LW]`  | Lumia Work  | Espaços, board, work items, filtros, workflows, screens                           |
| `[LC]`  | Lumia Chat  | Conversas, respostas e anexos do chat                                             |
| `[LD]`  | Lumia Docs  | Documentação do repositório e das features                                        |
| `[PLT]` | Plataforma  | O que cruza os produtos: infra, segurança, contratos e padrões comuns             |
| `[BILL]`| Cobrança    | Planos, pagamentos, crédito e o `pagamentos-backend`                              |

O prefixo é **obrigatório**: o guard do Claude (`.claude/hooks/guard.sh`) recusa título sem ele. Quando o produto não
é claro, quem cria a issue pergunta ao dono do produto e traz um prefixo recomendado, com o motivo.

`[DOC]` **não é prefixo oficial** (decisão em aberto). A issue #767 o usa por ser de documentação. Um prefixo novo só
entra com decisão de quem coordena o produto. Uma sub-issue (`historia.yml`) copia o prefixo da issue pai.

### Exemplos corretos

```
[LW] adicionar exportação de relatórios em PDF
[LC] corrigir expiração prematura de token JWT no chat
[LD] documentar o fluxo de onboarding de novo serviço
[LW] extrair contexto de autenticação para hook dedicado
```

### Exemplos incorretos e por quê

| Título (errado)                        | Problema                                                  |
| -------------------------------------- | --------------------------------------------------------- |
| `fix: corrigir token JWT`              | Tipo no título; o tipo é só a label, e falta o prefixo    |
| `bug no login`                         | Sem prefixo, sem descrição do problema real               |
| `[LW] Feature nova`                    | Não diz o que é a feature                                 |
| `[LW] Corrigir o problema que o joao achou` | Referência pessoal que não documenta nada            |
| `[LW] Fix`                             | Sem descrição                                             |

### Regras

- Prefixo entre colchetes, um espaço, e a frase em minúsculas (exceto siglas).
- Sem ponto final.
- Verbo no infinitivo: "adicionar", "corrigir", "remover", não "adicionado" ou "foi removido".
- Máximo de ~72 caracteres.

---

## Corpo da issue

O template já guia o que preencher, mas o princípio geral é:

1. **O que**: descreva o problema ou a necessidade de forma objetiva.
2. **Por que**: qual impacto ou dor isso resolve?
3. **Como verificar**: critérios de aceite ou passos para reproduzir.

Não deixe campos vazios com "N/A" ou "-". Se o campo não se aplica, omita ou explique brevemente.

---

## Labels

As labels estão alinhadas com os types do Conventional Commits. Use-as para filtrar e priorizar o backlog:

| Label         | Tipo de commit correspondente | Quando usar                               |
| ------------- | ----------------------------- | ----------------------------------------- |
| `bug`         | `fix`                         | Comportamento incorreto ou erro           |
| `enhancement` | `feat`                        | Nova funcionalidade ou melhoria           |
| `task`        | `chore`, `refactor`, `build`  | Trabalho técnico interno                  |
| `ci`          | `ci`                          | Pipelines e automação                     |
| `docs`        | `docs`                        | Documentação                              |
| `performance` | `perf`                        | Otimização de performance                 |
| `test`        | `test`                        | Cobertura e qualidade de testes           |
| `breaking`    | `feat!` / `BREAKING CHANGE`   | Mudança incompatível com versão anterior  |

---

## Board do projeto (Lumia Monorepo Board)

Toda issue criada deve estar no **Lumia Monorepo Board** (GitHub Projects #4, organização `codeformdev`) e ter **Status, Size, Estimate e Priority sempre preenchidos**. O GitHub adiciona a issue ao board sozinho; os campos não são preenchidos sozinhos.

O formulário `.yml` não grava campos do board, e o `gh issue create` não renderiza o formulário. Por isso o preenchimento é feito logo após a criação, com `gh project item-edit`.

Esta seção é o **único** lugar onde o critério de Size, Estimate e Priority está definido; o `CLAUDE.md` e o comando `/issue` (comum aos dois fluxos) aponta para cá.

| Campo      | Valores                                      | Como derivar                                                                     |
| ---------- | -------------------------------------------- | -------------------------------------------------------------------------------- |
| `Status`   | Backlog, Ready, In progress, In review, Done | Issue nova entra em `Backlog`. Os demais valores seguem o andamento do trabalho. |
| `Size`     | XS, S, M, L, XL                              | O tamanho da mudança ou do escopo.                                               |
| `Estimate` | número (escala Fibonacci: 1, 2, 3, 5, 8, 13) | O esforço do desenvolvedor.                                                      |
| `Priority` | P0, P1, P2, P3                               | A influência na usabilidade do usuário.                                          |

Os três saem de **raciocínio sobre a complexidade real da issue**: leia a issue e o código que ela toca e argumente cada
valor com o que viu. Não use uma tabela de condições nem um palpite, e registre a justificativa de cada valor.

**Size: o tamanho da mudança ou do escopo.** Quanto do sistema a issue toca (arquivos, módulos, serviços, contratos) e
o quão grande é o assunto. Vale mesmo quando a entrega é um estudo, porque o que se estuda é grande. XS é um ajuste
pontual; XL é uma iniciativa e pede considerar dividir.

**Estimate: o esforço do desenvolvedor.** Mede o trabalho de quem vai fazer, não o tamanho da mudança. Ainda vai ter que
desenvolver ou só decidir? Vai ter que estudar o problema antes? O escopo é grande e exige estudar mais? Uma causa já
localizada e medida pesa menos que um diagnóstico por fazer. Por isso issues do mesmo Size podem ter Estimates
diferentes. Acima de 13, divida a issue.

**Priority: quanto a issue influencia a usabilidade do usuário.** Quebra o sistema? Dá para usar, mas fica mais
trabalhoso ou pior? O sistema se mantém? Confirme no código que o sintoma de fato alcança o usuário: um campo ausente que
o parser tolera, por exemplo, não quebra a tela. P0 é o sistema que não se mantém (parado, perda de dado ou segurança);
P3 é o que o usuário quase não nota. A Priority **não** mede a importância da issue para o roadmap nem o contorno
interno da equipe; isso vive no roadmap, nas datas e nas dependências.

Sub-issues (uma por história) **não ficam no board**: só a issue pai fica. Depois de criar e vincular uma sub-issue,
remova o item dela do board e não preencha Size, Estimate nem Priority.

---

## Referenciando issues em commits

Há duas intenções diferentes ao mencionar uma issue num commit:

### 1. Apenas mencionar (sem fechar)

Use quando o commit está relacionado à issue mas não a resolve por completo.

```
Refs #123
Related to #123
See #456
```

**Exemplo de commit:**

```
feat(lumia-backend): adiciona endpoint de webhook de pagamento

Implementa a rota POST /webhooks/pagamentos e o handler de eventos.
A validacao de assinatura sera implementada em seguida.

Refs #87
```

### 2. Fechar a issue automaticamente

Use quando o commit resolve completamente a issue. O GitHub fecha a issue automaticamente quando o commit chega na branch **padrão** do repositório (neste caso, `main`).

As palavras-chave aceitas pelo GitHub são:

| Palavra-chave  | Alias aceitos                          |
| -------------- | -------------------------------------- |
| `Closes #n`    | `Close #n`, `Closed #n`               |
| `Fixes #n`     | `Fix #n`, `Fixed #n`                  |
| `Resolves #n`  | `Resolve #n`, `Resolved #n`           |

**Exemplo de commit:**

```
fix(lumia-auth): corrige expiracao prematura de token JWT

O calculo de expiracao assumia fuso horario local enquanto o servidor
usa UTC, causando tokens expirados 5 minutos antes do previsto.

Closes #142
```

> **Atenção:** `Closes #n` em um commit de uma branch de trabalho **não** fecha a issue imediatamente. A issue só é fechada quando esse commit chegar na branch padrão (`main`). Em `development`, o link aparece na issue mas ela permanece aberta.

---

## Referenciando issues em PRs

O corpo do PR é o lugar mais comum e recomendado para linkar issues. O GitHub exibe o link claramente na sidebar da issue e fecha automaticamente ao mergear o PR na branch padrão.

### No template de PR

O campo "O que mudou" é o lugar certo:

```markdown
## O que mudou

Implementa o sistema de webhook para eventos de pagamento.
A assinatura HMAC-SHA256 garante a autenticidade da origem.

Closes #87
Refs #91
```

### Múltiplas issues num PR

Um PR pode referenciar mais de uma issue:

```markdown
Closes #87
Closes #89
Refs #91
```

### Issues em PRs de promote (development → main)

PRs de promote normalmente cobrem vários commits e issues. Liste todas as issues que serão fechadas com o merge:

```markdown
## O que mudou

Promote das features da sprint de billing para main.

Closes #87
Closes #89
Closes #94
Refs #101
```

---

## Onde colocar o link — commits vs PR

| Situação                                                   | Onde colocar        |
| ---------------------------------------------------------- | ------------------- |
| O commit resolve diretamente a issue                       | No commit **e** no PR |
| O PR agrupa vários commits que juntos resolvem a issue     | Só no PR            |
| O commit está relacionado mas não resolve                  | `Refs #n` no commit |
| PR de promote que fecha várias issues de uma sprint        | Só no PR            |

A regra prática: **sempre coloque no PR**. Adicionar no commit também é válido, mas o PR é garantido de chegar na branch padrão.

---

## Fechamento correto vs fechamento errado

### Correto — issue ligada ao PR que a resolve

```markdown
## O que mudou
Corrige o cálculo de expiração de token JWT.
Closes #142
```
Quando o PR é mergeado em `main`, a issue #142 é fechada e aparece linkada na GitHub Release correspondente.

### Incorreto — fechar manualmente sem link

Fechar a issue manualmente pelo botão "Close issue" sem associá-la a um PR ou commit desconecta o histórico. Não fica claro qual mudança resolveu o problema.

### Incorreto — referenciar no commit mas esquecer o PR

O `Closes #n` só num commit interno depende desse commit chegar à branch padrão; o corpo do PR é o ponto garantido. **Sempre inclua no corpo do PR.**

---

## Fluxo completo: issue → branch → commit → PR → fechamento

```
1. Abre issue #142
   Título: [LC] corrigir expiração prematura de token JWT
   Label: bug | Serviço: lumia-auth

2. Cria branch a partir da issue, com o número
   fix/142-jwt-expiration

3. Desenvolve e commita (um serviço por commit)
   fix(lumia-auth): corrige expiracao prematura de token JWT

   Refs #142   ← menciona mas não fecha ainda

4. Abre PR para development
   Título: não-convencional, rótulo livre ("Expiração de token JWT")
   Corpo:
     Closes #142   ← fechará quando chegar em main

5. Merge commit em development ("Create a merge commit")
   → Issue aparece como "linked" mas ainda aberta

6. PR de promote: development → main (merge commit)

7. Merge em main
   → GitHub fecha automaticamente a issue #142
   → Link aparece na release do lumia-auth
```

Sem issue, não há número de branch: crie a issue antes (`/issue`).

---

## Checklist antes de fechar uma issue manualmente

Evite fechar issues manualmente. Mas se precisar, certifique-se de que:

- [ ] A issue foi de fato resolvida (não apenas descartada).
- [ ] O PR ou commit responsável está linkado nos comentários ou no corpo.
- [ ] Se a issue foi descartada (não será feita), use a label `wontfix` e explique o motivo antes de fechar.

---

## Referências

- [commits.md](./commits.md) — padrão de commits e branches
- [Manual de deploy](../deploy/README.md) — fluxo de release, versionamento e deploy
- [GitHub Docs — Linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/linking-a-pull-request-to-an-issue)
