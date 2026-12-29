---
name: documentation
description: Documenta o que uma sprint entregou. Cria ou atualiza o documento da feature em docs/features e, quando a sprint traz um conceito novo, a página em docs/conceitos, sempre a partir do código final. Cria também um motion (SVG animado escuro) quando o assunto pede e o usuário confirma. É chamada pelo execute dos fluxos codeform e sprint; use também quando o usuário pedir para documentar uma feature ou para criar um motion.
---

# Documentation — documentar o que a sprint entregou

Esta skill é o **único lugar** que escreve a documentação de uma sprint. Os fluxos `codeform` e `sprint` a chamam em vez de cada um repetir a regra. O comando de entrada é `/documentation`; a regra de quando o documento é obrigatório continua na §5.1.1 da `methodology.md` de cada fluxo, e `release` e `ci-check` continuam bloqueando o PR quando ele falta.

## Quem chama e quando

| Fluxo | Quando chama |
|---|---|
| `codeform` | no `/codeform:execute`, depois do Gate log: o código já é o final, com review e security fechados |
| `sprint` | no `/sprint:execute`, ao fim da sprint; e `/sprint:review` ou `/sprint:security` chamam de novo com `--update` quando uma correção aprovada mudou um comportamento que o documento descreve |
| qualquer um | `/documentation <sprint>` direto, por exemplo para documentar uma feature antiga |
| qualquer um | `/documentation <página> --motion`, para criar só o motion de uma página que já existe, sem sprint |

## O que ela escreve

1. **O documento da feature**, em `docs/features/<produto>/<conceito>/README.md`, a partir do modelo que o projeto declara para ele (`CLAUDE.md`, seção "Delivering an Issue", e `docs/templates/`).
2. **Uma página de conceito**, em `docs/conceitos/`, só quando a sprint introduz ou muda um conceito que o time precisa entender (um termo novo, um mecanismo, a relação entre dois conceitos). Não se cria por padrão.
3. **Um motion**, só quando passa no teste de [`motion.md`](motion.md) **e** o usuário confirma. A maior parte da documentação não precisa de motion.

Fora do escopo: runbooks (`docs/runbooks/`), que são procedimentos operacionais com tarefa própria na sprint e não são publicados no site.

## Regras que não mudam

- **Só afirma o que leu no código.** Comportamento descrito cita `caminho:linha` na leitura; o que não deu para confirmar fica como "não confirmado" ou fora do texto, nunca como fato.
- **Data de atualização.** Todo documento que a skill cria ou altera (feature, conceito) tem logo abaixo do título a linha `<small class="doc-updated">Última atualização: AAAA-MM-DD</small>`, com a data da própria execução. Se o projeto declara outro formato, siga o dele.
- **Cirúrgica.** Só o que a sprint mudou; o que não mudou não é reescrito.
- **Nada sensível.** Sem dado de cliente, segredo, IP ou host interno nos exemplos: o site publica `engenharia/`, `features/`, `conceitos/`, `design-system/` e `visao-geral/`.
- **Números e exemplos reais**, tirados do repositório ou da issue. Exemplo genérico é permitido; número inventado, não.
- **pt-BR**, com os nomes de arquivo no padrão do `docs/README.md` (kebab-case minúsculo, sem acento).

## Procedimento

1. **Resolver o alvo.** Sprint (`SPRINT_NN_*.md`), iniciativa, issue `#<n>`. Ler na íntegra o `PROJECT_CONTEXT.md` e a sprint. Achar a task `[Docs]`, a declaração "Documento de feature" e a declaração "Motion".
   - Sprint que declarou "Documento de feature: nenhum — <motivo>": nada a documentar. Dizer isso e parar.
   - Sprint de feature **sem** a task `[Docs]` e sem a declaração: é lacuna do plano. Parar e avisar; não improvisar.
2. **Ler o código final.** O diff real da sprint e, na íntegra, os arquivos cujo comportamento o documento vai descrever. Ler também o template e o documento existente, se houver.
3. **Escrever o documento da feature.** Feature nova: criar pelo modelo, com as seções dele. Mudança ou correção: seguir as regras de atualização do próprio modelo e do `CLAUDE.md` (a data de última atualização e as seções que a mudança tornou falsas). Não copie desta skill o nome do modelo nem os campos dele: leia-os do projeto, porque mudam.
4. **Conceito novo?** Se sim, escrever a página em `docs/conceitos/`: curta (o que é, por que existe, como se relaciona), com o par de conceitos linkado entre si, e apontando para o manual de deploy ou para o documento da feature em vez de repetir o que eles já dizem. Atualizar o `docs/conceitos/README.md`. Se não, pular.
5. **Motion: decidir** pelo teste de [`motion.md`](motion.md), seção "Quando criar".
   - A sprint declarou `Motion: <assunto>`: reavalie contra o que ficou pronto. Se ainda passa, **pergunte ao usuário** (com o custo) e só crie com o "sim". Se deixou de passar, diga por quê e pergunte se cancela.
   - A sprint declarou `Motion: nenhum`, ou não declarou, e o teste passa: **sugira** em uma pergunta, sem criar.
   - Sem "sim" explícito, **não cria**. Na dúvida, não cria.
6. **Criar o motion**, se confirmado: seguir [`motion.md`](motion.md) inteiro, inclusive a verificação.
7. **Validar.** Em `docs/site`, com `nvm use`: `npm run sync` (os links) e `npm run build`; com motion, também as verificações de `motion.md`. Colar as saídas.
8. **Registrar na sprint.** Marcar a task `[Docs]` como `[x]` só com o documento escrito e a evidência colada. Se o motion foi criado, escrever o caminho dele na declaração "Motion" da sprint.
9. **Commits.** Siga a regra do fluxo que chamou (o `execute` do `codeform` só commita em `--lane` ou quando o usuário pede; nunca faz push). Quando commitar, o repositório exige o documento em **commit próprio** `docs(docs): ...`, um pacote por commit, e o motion em outro commit, com o corpo explicando o porquê e o `Co-Authored-By`.

## Motion em página existente (`--motion`)

Quando o alvo é uma página que já existe e não há sprint, não há task `[Docs]` nem declaração para conferir: os passos 1, 3, 4 e 8 não se aplicam. O pedido explícito do usuário vale como o "sim" do passo 5, mas o teste de [`motion.md`](motion.md) ainda roda e, se **não** passar, diga por quê e pergunte antes de seguir. O resto é igual: ler a página inteira, achar o exemplo **real** e a fonte dele, criar o motion ao lado da página, referenciá-lo na página com texto alternativo e uma frase que diz o que o exemplo é, validar (passo 7) e commitar (passo 9).

## Modo atualização (`--update`)

Chamado quando uma correção aprovada mudou o comportamento descrito. Reler o documento e o motion afetados, ajustar **só o que mudou** (no motion, editar o gerador e regenerar) e repetir a validação. Nada novo é criado nesse modo.

## Relatório ao usuário

Na ordem: o que foi escrito (arquivos); o que mudou nele e por quê; o motion (criado, ou "não criado" com o motivo, ou a pergunta pendente); as evidências (`sync`, `build`, verificações); decisões que ficam com o usuário; próximo passo. Cada explicação segue só na versão simples, com um desenho visual (diagrama renderizado, com movimento quando for um fluxo) quando o assunto for fluxo ou estrutura, e termina com um TL;DR, que é a última coisa do texto.

## Portão

Documentação escrita, task `[Docs]` `[x]` com evidência e, se houve motion, verificado. Se algo ficou pendente de decisão do usuário, a sprint **não** segue.
