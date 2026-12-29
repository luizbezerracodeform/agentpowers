---
name: documentation
description: "Documenta o que uma sprint entregou: o documento da feature em docs/features, a página de conceito em docs/conceitos quando há conceito novo e, só se o assunto pedir e o usuário confirmar, um motion (SVG animado escuro). Chamada pelo execute dos fluxos codeform e sprint."
argument-hint: "<sprint (número, arquivo ou título) | página> [--initiative <produto>/<n>-<slug>] [--update | --motion]"
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - Grep
---

<execution_context>
Antes de prosseguir, leia na íntegra:
- `../skills/documentation/skill.md` — o procedimento, as regras e o portão.
- `../skills/documentation/motion.md` — quando criar um motion e o modelo dele. Leia mesmo que a decisão seja não criar: é ele que define o teste.
- `docs/README.md` e o `CLAUDE.md` da raiz — onde cada tipo de documento vai, o padrão de nomes e a regra de commit do documento de feature.
</execution_context>

<objective>
Documentar a sprint indicada (`$ARGUMENTS`) a partir do **código final**: o documento da feature, a página de conceito se houver conceito novo e, só com o "sim" do usuário, um motion. Com `--update`, ajustar só o que uma correção aprovada mudou. Com `--motion` e uma página existente, criar só o motion dela (ver "Motion em página existente" em `skill.md`).
</objective>

<process>
Siga o `procedimento` de `skill.md`, passo a passo.
</process>

<guardrails>
- **Só afirma o que leu no código** (cite `caminho:linha`); o que não deu para confirmar não vira fato.
- **O motion nunca é criado sem o "sim" explícito do usuário**, e na dúvida não é criado.
- **Cirúrgica:** só o que a sprint mudou. Sem dado de cliente, segredo, IP ou host interno.
- **Sem `git push`.** Commits só como o fluxo que chamou permite.
- **Suba a confusão, não a esconda:** se o código e a sprint divergirem sobre o que a feature faz, pare, nomeie a divergência e pergunte antes de escrever.
</guardrails>

<gate>
Documentação escrita, task `[Docs]` `[x]` com evidência e, se houve motion, verificado: "Documentação pronta. Siga o fluxo." Com decisão pendente do usuário: "Documentação aguardando decisão: <qual>."
</gate>
