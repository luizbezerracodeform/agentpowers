# PROJECT_CONTEXT — {{NOME_DA_INICIATIVA}}

<small class="doc-updated">Última atualização: {{AAAA-MM-DD}}</small>

> Preencha cada seção a partir do estudo aprovado no `/codeform:brainstorm`. Linguagem **clara para qualquer dev**.
> Remova as instruções entre `<!-- -->` ao final. Seções marcadas **(obrigatória)** não podem faltar.
> Títulos, rótulos em negrito e valores fixos ficam exatamente como escritos aqui, em pt-BR (outros comandos os
> procuram por este texto); o conteúdo em prosa que você escreve abaixo deles é em pt-BR (regra de idioma de saída da metodologia).

## 1. Objetivo deste documento
<!-- Mantenha estes três bullets no documento gerado: ele consolida o desenho funcional e operacional da
     iniciativa; deixa claro **onde queremos chegar**, **por que** este é o desenho correto e **como**
     chegaremos lá; lista as regras obrigatórias da iniciativa. -->
- {{consolida o desenho funcional e operacional da iniciativa}}
- {{deixa claro **onde queremos chegar**, **por que** este é o desenho correto e **como** chegaremos lá}}
- {{lista as regras obrigatórias da iniciativa}}

## 2. Objetivo final da implementação **(obrigatória)**
<!-- Descrição narrativa do estado final desejado. Fluxo final passo a passo. Regras de negócio
     obrigatórias. Resultado esperado. -->

## 2.1 Wireframe **(obrigatória se a iniciativa toca frontend)**
<!-- Link do artifact (canvas de alta fidelidade do /codeform:brainstorm) e caminho de
     docs/sprints/{{iniciativa}}/WIREFRAME_{{TEMA}}.html ({{iniciativa}} = <produto>/<n>-<slug>, metodologia §2). É a fonte de verdade visual:
     o /codeform:execute implementa o frontend com base nele e o atualiza quando o frontend muda;
     o revisor do /codeform:execute confere a UI real contra ele. Sem frontend: escreva "Não se aplica — sem
     frontend". -->
- Artifact: {{URL_DO_ARTIFACT}}
- Fonte: `docs/sprints/{{iniciativa}}/WIREFRAME_{{TEMA}}.html`

## 3. Princípios obrigatórios de engenharia
<!-- Ex.: sem fluxo paralelo suportado; implementar direto na fonte; responsabilidades claras;
     idempotência e auditabilidade. Inclua aqui as regras MANDATORY relevantes para esta iniciativa. -->

## 4. Diagnóstico do estado atual
<!-- O que está quebrado/incompleto hoje. Arquivos observados que mostram o problema
     (paths relativos à raiz do projeto). Conclusões do diagnóstico. -->

## 5. O que a documentação oficial nos mostra
<!-- Opcional. Decisões embasadas em docs oficiais (via context7). Liste as referências. -->

## 6. Domínios e sprints candidatas **(obrigatória)**
<!-- Uma subseção por domínio. Lista as sprints que cobrirão aquele domínio — cada sprint agrupa
     histórias relacionadas, sem virar um contrato formal por feature. -->
### 6.1 `{{domínio-A}}`
- {{história/capacidade-1}} — {{resumo de uma linha}}
- {{história/capacidade-2}} — {{resumo}}
### 6.2 `{{domínio-B}}`

## 7. Conceitos principais do domínio
<!-- Cada conceito/entidade com seus campos principais e como se relacionam. -->

## 8. Fluxo final, didático e completo **(obrigatória)**
### 8.1 Etapa 1 — {{NOME}}
### 8.2 Etapa 2 — {{NOME}}
<!-- Todas as etapas do fluxo, em ordem. -->

## 9. Árvore de arquivos e pastas impactadas **(obrigatória)**
<!-- Notação [criar] / [modificar] / [remover]. Paths relativos à raiz do projeto. -->
```text
docs/sprints/{{iniciativa}}/
  PROJECT_CONTEXT.md           [criar]
  SPRINTS_OVERVIEW.md          [criar]
  SPRINT_01_{{TITULO}}.md      [criar]
  SPRINT_02_{{TITULO}}.md      [criar]
src/
  {{modulo}}/
    {{arquivo}}.ts              [criar]
    {{arquivo-existente}}.ts    [modificar]
```

## 10. Modelo de dados alvo
### 10.1 Tabelas/coleções novas ou remodeladas
### 10.2 Tabelas/coleções antigas a remover
### 10.3 Chaves e unicidades recomendadas

## 11. Como chegaremos lá — fases **(obrigatória)**
<!-- Fases sequenciais de alto nível. Cada fase vira uma ou mais sprints no /codeform:plan, com a
     entrega esperada. Esta seção vira a base do SPRINTS_OVERVIEW.md. -->
### Fase 1 — {{nome}} → entrega: {{...}}
### Fase 2 — {{nome}} → entrega: {{...}}

## 11.1 Plano de paralelização **(obrigatória)**
<!-- Contrato do §6.1 da metodologia. O /codeform:plan o escreve, o dry-run o valida e o /codeform:orchestrate o lê.
     Paralelismo que não está provado aqui não existe. Extraia os paths das TASKS de cada sprint e calcule
     as interseções — não presuma. Iniciativa totalmente serial: veredito `serial` e as demais linhas apenas
     o justificam (qual path/dependência o impede). -->
- **Veredito:** {{serial | parcial | total}}

<!-- FORMATO OBRIGATÓRIO: diagrama em TRAÇOS (ASCII, dentro de ```text). Sem tabela e sem Mermaid.
     Um bloco por linha: "BLOCO X  SNN  título  [TIER]" + o serviço/paths na linha de baixo. `|` e `v` = dependência
     (a de baixo só começa depois da de cima). Sprints paralelas ficam lado a lado, abrem com `+----+` e fecham
     com a linha "merge: SNN -> SMM". Depois do diagrama, uma linha "Como ler" e a lista "Paths que as tasks tocam"
     (uma linha por sprint) — é a entrada de interseção que o /codeform:orchestrate confere. -->
```text
 BLOCO A    S01  {{título}}                      [{{LEVE|MÉDIO|PESADO|CRÍTICO}}]
            |    {{serviço}}: {{paths}}
            v
 BLOCO B    S02  {{título}}                      [{{TIER}}]
            |    {{serviço}}: {{paths}}
            +-----------------------------+
            |                             |
            v                             v
 BLOCO C    S03  {{título}}               S04  {{título}}
 (PARALELO)      [{{TIER}}]                    [{{TIER}}]
                 {{serviço}}: {{paths}}        {{serviço}}: {{paths}}
            |                             |
            +------- merge: S03 -> S04 ---+
            |
            v
 BLOCO D    S05  {{título}}                      [{{TIER}}]
                 {{serviço}}: {{paths}}
```

**Como ler:** {{cada `|` e `v` é uma dependência; só as sprints lado a lado dentro do mesmo bloco rodam ao
mesmo tempo. O tier de cada sprint está entre colchetes.}}

**Paths que as tasks tocam** (entrada de interseção):
- S01 `{{paths}}`
- S02 `{{paths}}`

- **Arquivos de contenção** (editados por mais de uma sprint, ou lidos por uma depois de editados por outra):
  `{{arquivo}}` — dono único: SPRINT_NN. Sem dono único, as sprints não são paralelas.
- **Ordem de merge** de cada bloco paralelo: {{SPRINT_NN → SPRINT_MM}}.
- **Independência verificada por:** {{ex.: interseção de paths vazia entre as sprints do bloco X}}.

## 12. Casos de teste obrigatórios
### 12.1 {{cenário}}
<!-- Passo a passo do teste que prova que o objetivo foi alcançado. -->

## 13. Riscos e decisões de implementação
### 13.1 Risco: {{...}}
- **Risco:** {{o que pode dar errado}}
- **Decisão:** {{o que faremos para evitar}}

### 13.9 Decisões do usuário
<!-- §0.11 da metodologia. Cada resposta que o usuário dá a uma decisão que a issue não deixou explícita vira uma linha
     aqui, na ordem decidida, e também vai para "Decisões e fontes" da sprint. Nunca apague uma linha: uma
     resposta que muda outra acrescenta uma linha nova. -->
| ID | Decisão | Data | Fonte |
|---|---|---|---|
| D-01 | {{o que foi decidido}} | {{AAAA-MM-DD}} | {{a conversa · issue #n, comentário}} |

## 14. Onde queremos chegar e como chegaremos lá **(obrigatória)**
### Onde queremos chegar
### Como chegaremos lá
### Regra final desta iniciativa
