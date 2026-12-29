# Uso: python3 fluxo_de_trabalho_animacao.py <saida.svg> (gera docs/engenharia/metodology/fluxo-de-trabalho/fluxo-de-trabalho-animacao.svg)
import sys

import kit
from kit import G, P, W, TEXT, MUTED, ACCENT, AMBER, GREEN, RULE, EO, window, text

T = kit.T = 60.0

INTRO_END, A_S, B_S, C_S, FIM_S = 2.5, 2.75, 23.0, 48.0, 56.5
END = {"a": 22.5, "b": 47.75, "c": 56.25}

# Fonte: as tabelas de fluxo-com-skills-e-commands.md (comandos, portões, fases e correspondência entre os fluxos),
# .claude/skills/documentation/skill.md (quem chama e o que escreve) e a iniciativa #767 (SPRINTS_OVERVIEW.md linhas 20 e 36).
PX, PY, PW, PH = 500, 60, 720, 600
LX, LW = PX + 40, 320
DX, DW = PX + 390, PW - 430


def left(label1, label2, sub1, sub2, t0, t_out, mode="rm-hide", size=64):
    return (
        G(text(80, 250, size, TEXT, label1, 800) + text(80, 250 + size + 8, size, TEXT, label2, 800), window(t0, t_out, 0.6, tx=40), mode)
        + G(text(82, 384, 28, MUTED, sub1) + text(82, 420, 28, MUTED, sub2), window(t0 + 0.6, t_out, 0.6, ty=16), mode)
    )


def gate(cx, cy, r=12):
    return f'<path d="M{cx} {cy - r} L{cx + r} {cy} L{cx} {cy + r} L{cx - r} {cy} Z" fill="{AMBER}"/>'


def pill(x, y, w, color, label, h=40, size=22, mono=True):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h // 2}" fill="{color}" fill-opacity=".14" stroke="{color}" stroke-width="2"/>'
        + text(x + w / 2, y + h / 2 + 8, size, TEXT if color in (ACCENT, MUTED) else color, label, 600, "middle", mono)
    )


def panel(t0, t_out, inner, mode="rm-hide"):
    frame = f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="24" fill="none" stroke="{RULE}" stroke-width="2"/>'
    return G(frame + inner, window(t0, t_out, 0.6, tx=50), mode)


def item(inner, t, t_out, mode="rm-hide", dur=0.5, **kw):
    return G(inner, window(t, t_out, dur, **kw), mode)


# Abertura: as três partes da página em coluna.
RX = 820
ys = [190, 330, 470]
PARTS = ["fluxo codeform", "fluxo sprint", "skill documentation"]
intro = [G(f'<path d="M{RX} {ys[0]} V{ys[-1]}" stroke="{MUTED}" stroke-width="3" stroke-linecap="round"/>', window(0.3, INTRO_END, 0.8), "rm-hide")]
for k, (name, y) in enumerate(zip(PARTS, ys)):
    node = (
        f'<circle cx="{RX}" cy="{y}" r="34" fill="{ACCENT}" fill-opacity=".2" stroke="{ACCENT}" stroke-width="3"/>'
        + text(RX, y + 10, 28, TEXT, str(k + 1), 700, "middle")
        + text(RX + 60, y + 10, 30, TEXT, name, 600)
    )
    intro.append(item(node, 0.4 + k * 0.5, INTRO_END, s=0.7))
intro_art = "".join(intro)
intro_title = G(
    text(80, 330, 110, TEXT, "Dois fluxos", 800) + text(80, 440, 110, TEXT, "e uma skill", 800),
    [(0.0, P(0, tx=40, e=EO)), (0.55, P(1)), (INTRO_END, P(1, e=EO)), (2.75, P(0))], "rm-hide",
)
intro_sub = G(
    text(84, 500, 30, MUTED, "do pedido ao PR, com o humano aprovando"),
    [(0.05, P(0, ty=16, e=EO)), (0.6, P(1)), (INTRO_END, P(1, e=EO)), (2.75, P(0))], "rm-hide",
)


def walk(s, end, title, cmds, first, step, row_h, caption):
    """Painel que percorre os comandos de um fluxo: a lista fica fixa, o comando ativo ganha um anel e o detalhe dele troca ao lado."""
    ry = lambda i: PY + 110 + i * row_h
    inner = item(text(LX, PY + 60, 24, ACCENT, title, 700, "start", True), s + 0.3, end, ty=10)
    for i, c in enumerate(cmds):
        inner += item(pill(LX, ry(i) - 22, LW, MUTED, c["cmd"], h=38), s + 0.5 + i * 0.1, end, tx=24)
    for i, c in enumerate(cmds):
        t0 = s + first + i * step
        t1 = end if i == len(cmds) - 1 else t0 + step
        inner += item(f'<rect x="{LX - 6}" y="{ry(i) - 28}" width="{LW + 12}" height="50" rx="25" fill="none" stroke="{ACCENT}" stroke-width="3"/>', t0, t1, dur=0.25)
        det = "".join(text(DX, PY + 150 + k * 32, 22, TEXT, ln) for k, ln in enumerate(c["lines"]))
        y = PY + 150 + len(c["lines"]) * 32 + 20
        if c.get("gate"):
            det += gate(DX + 10, y + 6)
            det += "".join(text(DX + 32, y + 14 + k * 30, 22, AMBER, ln, 500) for k, ln in enumerate(c["gate"]))
            y += 14 + len(c["gate"]) * 30 + 20
        if c.get("tag"):
            det += pill(DX, y, DW, ACCENT, c["tag"], h=38, size=20)
        inner += item(det, t0, t1, dur=0.3, tx=16)
    inner += item(text(PX + PW / 2, PY + PH - 36, 22, MUTED, caption, 400, "middle"), s + 1.0, end, ty=10)
    return inner


# Cena 1: o fluxo codeform, comando a comando.
CODEFORM = [
    {"cmd": "/codeform:issue", "lines": ["Cria a issue do problema,", "com estudo e board."], "gate": ["você confirma o título", "e os valores do board"]},
    {"cmd": "/codeform:brainstorm", "lines": ["Estuda o código, cria a", "branch e o wireframe."], "gate": ["você aprova o", "entendimento e o desenho"]},
    {"cmd": "/codeform:plan", "lines": ["Escreve o contexto e as", "sprints; simula num agente", "limpo (dry-run)."], "gate": ["você aprova os artefatos", "e resolve os gaps"]},
    {"cmd": "/codeform:execute", "lines": ["Implementa uma sprint e", "chama o revisor e, se o", "risco pedir, a segurança."], "gate": ["achado sensível ou", "crítico vai para você"]},
    {"cmd": "/codeform:orchestrate", "lines": ["Só no Orca: roda 2 ou", "mais sprints independentes", "em paralelo."], "gate": ["você aprova o plano", "de despacho"]},
    {"cmd": "/codeform:release", "lines": ["Valida as convenções,", "roda o ci:check completo", "e abre o PR."], "gate": ["qualquer falha ou aviso", "para e avisa você"]},
]
a_panel = panel(A_S, END["a"], walk(A_S, END["a"], "codeform", CODEFORM, 0.9, 3.1, 62, "o issue é independente; os outros seguem em ordem"))
a_left = left("Fluxo", "codeform", "Um comando por etapa,", "o humano aprova cada uma", A_S + 0.3, END["a"])

# Cena 2: o fluxo sprint, fase a fase, com o equivalente no codeform.
SPRINT = [
    {"cmd": "/sprint:issue", "lines": ["Abre a issue no board."], "tag": "= /codeform:issue"},
    {"cmd": "/sprint:study", "lines": ["Estuda o código,", "sem criar nada."], "tag": "= /codeform:brainstorm"},
    {"cmd": "/sprint:wireframe", "lines": ["Wireframe de alta", "fidelidade, só se toca", "frontend."], "tag": "= /codeform:brainstorm"},
    {"cmd": "/sprint:write", "lines": ["Escreve o contexto e", "as sprints."], "tag": "= /codeform:plan"},
    {"cmd": "/sprint:dry-run", "lines": ["Simula as sprints e acha", "gaps; obrigatório antes", "do primeiro execute."], "tag": "= /codeform:plan"},
    {"cmd": "/sprint:execute", "lines": ["Implementa uma sprint."], "tag": "= /codeform:execute"},
    {"cmd": "/sprint:review", "lines": ["Revisão de código", "pós-execução."], "gate": ["você roda à parte;", "no codeform é automático"], "tag": "= /codeform:execute"},
    {"cmd": "/sprint:security", "lines": ["Auditoria de segurança", "pós-review."], "gate": ["você roda à parte;", "no codeform é automático"], "tag": "= /codeform:execute"},
    {"cmd": "/sprint:ci-check", "lines": ["Valida a branch", "antes do PR."], "tag": "= /codeform:release"},
]
b_panel = panel(B_S, END["b"], walk(B_S, END["b"], "sprint", SPRINT, 0.8, 2.6, 46, "mesmo caminho do codeform, um comando por fase"))
b_left = left("Fluxo", "sprint", "Um comando por fase,", "o mesmo caminho", B_S + 0.3, END["b"])

# Cena 3: a skill documentation e a relação com os dois fluxos (é a cena que carrega a ideia: fica parada, concluída, no movimento reduzido).
c, ce = C_S, END["c"]
inner = item(text(PX + 40, PY + 60, 24, ACCENT, "documentation", 700, "start", True), c + 0.3, ce, "rm-show", ty=10)
inner += item(pill(PX + 40, PY + 84, 300, MUTED, "codeform · execute", size=22), c + 0.6, ce, "rm-show", ty=10)
inner += item(pill(PX + 380, PY + 84, 300, MUTED, "sprint · execute", size=22), c + 1.2, ce, "rm-show", ty=10)
inner += item(pill(PX + 140, PY + 134, 440, MUTED, "sprint: review e security → --update", size=22, mono=False), c + 1.8, ce, "rm-show", ty=10)
inner += item(
    f'<path d="M{PX + 80} {PY + 124} V{PY + 214} M{PX + 640} {PY + 124} V{PY + 214}" stroke="{MUTED}" stroke-width="3" stroke-linecap="round"/>',
    c + 2.2, ce, "rm-show",
)
inner += item(
    f'<rect x="{PX + 40}" y="{PY + 214}" width="{PW - 80}" height="92" rx="24" fill="{ACCENT}" fill-opacity=".14" stroke="{ACCENT}" stroke-width="3"/>'
    + text(PX + PW / 2, PY + 258, 30, TEXT, "skill documentation", 800, "middle")
    + text(PX + PW / 2, PY + 290, 22, MUTED, "só afirma o que leu no código final", 400, "middle"),
    c + 2.6, ce, "rm-show", s=0.92,
)
OUT = [
    ("docs/features/<produto>/<conceito>/README.md", "a feature que a sprint entregou", MUTED),
    ("docs/conceitos/", "só se houver conceito novo", MUTED),
    ("motion", "só com o seu sim", AMBER),
]
for k, (path_txt, why, col) in enumerate(OUT):
    y = PY + 352 + k * 58
    t = c + 3.8 + k * 1.2
    lead = gate(PX + 52, y - 8) if col == AMBER else f'<circle cx="{PX + 52}" cy="{y - 8}" r="9" fill="{GREEN}"/>'
    inner += item(lead + text(PX + 80, y, 22, TEXT, path_txt, 600, "start", True) + text(PX + 80, y + 28, 22, col if col == AMBER else MUTED, why), t, ce, "rm-show", tx=30)
inner += item(pill(PX + 40, PY + PH - 56, PW - 80, AMBER, "release e ci-check: sem o documento, o PR é bloqueado", size=22, mono=False), c + 7.0, ce, "rm-show", ty=12)
c_panel = panel(c, ce, inner, "rm-show")
c_left = left("Skill", "documentation", "Chamada pelo execute", "dos dois fluxos", c + 0.3, ce, "rm-show", 52)

# Fechamento.
fim_l1 = G(text(640, 230, 56, TEXT, "Dois fluxos, uma skill.", 800, "middle"), window(FIM_S + 0.1, None, 0.6, tx=40), "rm-hide")
fim_l2 = G(text(640, 304, 56, ACCENT, "Quem aprova é você.", 800, "middle"), window(FIM_S + 0.9, None, 0.6, tx=40), "rm-hide")
fy = 470
parts = [
    item(pill(300, fy, 190, ACCENT, "codeform", h=48, size=24), FIM_S + 1.6, None, s=0.7),
    item(text(517, fy + 34, 30, MUTED, "+", 700, "middle"), FIM_S + 1.9, None),
    item(pill(545, fy, 170, ACCENT, "sprint", h=48, size=24), FIM_S + 1.9, None, s=0.7),
    item(f'<path d="M735 {fy + 24} H795" stroke="{MUTED}" stroke-width="3" stroke-linecap="round"/><path d="M805 {fy + 24} l-12 -9 v18z" fill="{MUTED}"/>', FIM_S + 2.2, None),
    item(pill(820, fy, 260, ACCENT, "documentation", h=48, size=24), FIM_S + 2.5, None, s=0.7),
]
fim_row = G("".join(parts), window(FIM_S, None, 0.3), "rm-hide")

out, style_slot, stage_slot = kit.svg_open(
    "Fluxo de trabalho com skills e commands",
    "Animação em cinco cenas: a página tem três partes; no fluxo codeform, cada comando, issue, brainstorm, plan, execute, orchestrate e release, "
    "com o que faz e o portão humano dele; no fluxo sprint, cada fase, de issue a ci-check, com o equivalente no codeform, e com review e security "
    "rodando à parte; a skill documentation é chamada pelo execute dos dois fluxos e, no sprint, de novo por review e security com --update; ela "
    "escreve o documento da feature, a página de conceito se houver conceito novo e o motion só com a confirmação do usuário, e sem o documento o "
    "PR é bloqueado; dois fluxos, uma skill, e quem aprova é o usuário.",
)
xml = kit.stage([intro_art, intro_title, intro_sub, a_panel, a_left, b_panel, b_left, c_panel, c_left, fim_row, fim_l1, fim_l2])
kit.finish(out, style_slot, stage_slot, xml, sys.argv[1])
