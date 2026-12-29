# Uso: python3 comentarios_fixados_animacao.py <saida.svg> (gera docs/features/lumia-work/work-items/comentarios-fixados-animacao.svg)
# Fonte: apps/lumia-frontend/src/modules/work-management/presentation/components/work-item-widgets/work-item-comments.widget.tsx
# (PinButton, PinnedMark, rótulos "Comentários" e "Mais recentes"), application/helpers/order-comments-with-pinned.ts (fixados no topo),
# work-item-history.widget.tsx:267 ("fixou um comentário"), types/work-realtime.types.ts:267 (WORK_ITEM_COMMENT_PIN_CHANGED).
# Nomes: fixtures de __tests__/work-item-comments.pinned.spec.tsx. Limite padrão 3, de 1 a 10: docs/features/lumia-work/work-items/comments.md e
# application/schemas/work-organization-settings.schema.ts.
import sys

import kit
from kit import A, G, P, BG, RULE, TEXT, MUTED, ACCENT, AMBER, GREEN, EO, EIO, arrow, box, heading, pill, pop, show, text, window

T = kit.T = 27.0

INTRO, SA, SB, SC, FIM = 0.0, 3.5, 9.5, 15.5, 22.0
END = {"intro": 3.25, "a": 9.25, "b": 15.25, "c": 21.75}

# Ícones do lucide-react usados pelo widget (viewBox 24).
ICON = {
    "pin": '<path d="M12 17v5"/><path d="M9 10.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24V16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-.76a2 2 0 0 0-1.11-1.79l-1.78-.9A2 2 0 0 1 15 10.76V7a1 1 0 0 1 1-1 2 2 0 0 0 0-4H8a2 2 0 0 0 0 4 1 1 0 0 1 1 1z"/>',
    "thumbs": '<path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2a3.13 3.13 0 0 1 3 3.88Z"/><path d="M7 10v12"/>',
    "smile": '<path d="M22 11v1a10 10 0 1 1-9-10"/><path d="M8 14s1.5 2 4 2 4-2 4-2"/><path d="M9 9h.01M15 9h.01M16 5h6M19 2v6"/>',
    "pencil": '<path d="M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"/><path d="m15 5 4 4"/>',
    "dots": '<circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/><circle cx="5" cy="12" r="1"/>',
    "sort": '<path d="m21 16-4 4-4-4"/><path d="M17 20V4"/><path d="m3 8 4-4 4 4"/><path d="M7 4v16"/>',
}


def icon(name, x, y, size, color):
    # transform-box:view-box com origem 0 0: o kit usa fill-box e centro em todo elemento, e a escala deslocaria o ícone
    k = size / 24
    return (
        f'<g transform="translate({x} {y}) scale({k:.3f})" style="transform-box:view-box;transform-origin:0 0" fill="none" stroke="{color}" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</g>'
    )


def big_pin_button(x, y, lit):
    return f'<g transform="translate({x} {y}) scale(1.7)" style="transform-box:view-box;transform-origin:0 0">{pin_button(0, 0, MUTED, lit)}</g>'


def pin_button(x, y, color=MUTED, lit=False):
    """Botão ghost `icon-sm` do widget; aceso = `bg-brand/10 text-brand`."""
    bg = f'<rect x="{x}" y="{y}" width="36" height="36" rx="8" fill="{ACCENT}" fill-opacity=".16"/>' if lit else ""
    return bg + icon("pin", x + 8, y + 8, 20, ACCENT if lit else color)


# Painel de comentários (cena A).
PX, PY, PW, PH = 540, 90, 660, 590
RH = 130
SLOT0 = PY + 90


def slot(k):
    return SLOT0 + k * RH


AUTHORS = {"bruno": ("Bruno Reis", "BR"), "paulo": ("Paulo Teixeira", "PT"), "ana": ("Ana Lima", "AL")}


def comment_row(x, y, key, w=PW, with_actions=True):
    """Linha do comentário na posição final (y = topo): avatar, nome, corpo em barras e a fileira de ações."""
    name, initials = AUTHORS[key]
    out = (
        f'<circle cx="{x + 54}" cy="{y + 30}" r="24" fill="{RULE}"/>'
        + text(x + 54, y + 38, 20, TEXT, initials, 600, "middle")
        + text(x + 100, y + 36, 24, TEXT, name, 700)
        + f'<rect x="{x + 100}" y="{y + 52}" width="{w - 190}" height="14" rx="7" fill="{RULE}"/>'
        + f'<rect x="{x + 100}" y="{y + 76}" width="{(w - 190) * 0.62:.0f}" height="14" rx="7" fill="{RULE}"/>'
    )
    if with_actions:
        for k, name_ in enumerate(["thumbs", "smile", "pencil"]):
            out += icon(name_, x + 108 + k * 44, y + 98, 20, MUTED)
        out += icon("pin", x + 108 + 3 * 44, y + 98, 20, MUTED)
        out += icon("dots", x + 108 + 4 * 44, y + 98, 20, MUTED)
    out += f'<path d="M{x + 30} {y + 128} H{x + w - 30}" stroke="{RULE}" stroke-width="2"/>'
    return out


def moving(inner, pts_before, t_move, off, t_end, mode="rm-show"):
    """Entra na posição inicial (`off` acima ou abaixo da final), troca de lugar em `t_move` e sai ao fim da cena."""
    pts = [
        (pts_before, P(0, ty=off + 16, e=EO)),
        (pts_before + 0.5, P(1, ty=off, e=EIO)),
        (t_move, P(1, ty=off, e=EIO)),
        (t_move + 0.8, P(1)),
        (t_end, P(1, e=EO)),
        (t_end + 0.25, P(0)),
    ]
    return G(inner, pts, mode)


# Abertura: uma lista de comentários e um deles sobe ao topo.
IX, IW = 880, 270
bars = ""
for k in range(3):
    bars += f'<rect x="{IX}" y="{190 + k * 100}" width="{IW}" height="72" rx="16" fill="none" stroke="{RULE}" stroke-width="3"/>'
    bars += f'<rect x="{IX + 24}" y="{190 + k * 100 + 24}" width="{IW - 100}" height="12" rx="6" fill="{RULE}"/>'
    bars += f'<rect x="{IX + 24}" y="{190 + k * 100 + 44}" width="{(IW - 100) * 0.6:.0f}" height="12" rx="6" fill="{RULE}"/>'
intro_list = show(bars, 0.3, END["intro"], "rm-hide", dur=0.6)
hot = (
    f'<rect x="{IX}" y="190" width="{IW}" height="72" rx="16" fill="{ACCENT}" fill-opacity=".16" stroke="{ACCENT}" stroke-width="3"/>'
    + icon("pin", IX + IW - 52, 190 + 18, 36, ACCENT)
    + f'<rect x="{IX + 24}" y="214" width="{IW - 100}" height="12" rx="6" fill="{ACCENT}" fill-opacity=".5"/>'
    + f'<rect x="{IX + 24}" y="234" width="{(IW - 100) * 0.6:.0f}" height="12" rx="6" fill="{ACCENT}" fill-opacity=".5"/>'
)
intro_hot = G(
    hot,
    [(1.2, P(0, ty=200, e=EO)), (1.7, P(1, ty=200, e=EIO)), (2.0, P(1, ty=200, e=EIO)), (2.9, P(1)), (END["intro"], P(1, e=EO)), (END["intro"] + 0.25, P(0))],
    "rm-hide",
)
intro_title = show(text(80, 380, 72, TEXT, "Comentário fixado", 800), 0.0, END["intro"], "rm-hide", tx=40, dur=0.6)
intro_sub = show(text(84, 450, 30, MUTED, "Os importantes ficam") + text(84, 490, 30, MUTED, "no topo do item"), 0.05, END["intro"], "rm-hide", ty=16, dur=0.6)

# Cena A: o clique no pino leva o comentário da Ana ao topo.
a = SA
t_click, t_move, t_mark = a + 2.2, a + 2.8, a + 3.6
panel = f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="22" fill="{BG}" stroke="{RULE}" stroke-width="2"/>'
head = (
    text(PX + 30, PY + 52, 28, TEXT, "Comentários", 700)
    + icon("sort", PX + PW - 190, PY + 28, 22, MUTED)
    + text(PX + PW - 160, PY + 50, 22, MUTED, "Mais recentes", 500)
)
a_panel = G(panel + head, window(a, END["a"], 0.6, tx=50), "rm-show")
a_title = heading("O pino leva o", "comentário ao topo", "Um clique, e ele sobe", "para todos que veem o item", a, END["a"], "rm-show", size=40)

# Posição final: Ana (fixada) no topo, depois Bruno e Paulo. Posição inicial: Bruno, Paulo, Ana.
ana = comment_row(PX, slot(0), "ana")
ana_lit = f'<rect x="{PX + 108 + 3 * 44 - 8}" y="{slot(0) + 90}" width="36" height="36" rx="8" fill="{ACCENT}" fill-opacity=".16"/>' + icon(
    "pin", PX + 108 + 3 * 44, slot(0) + 98, 20, ACCENT
)
ana_lit_g = G(ana_lit, [(t_click, P(0, s=0.6, e=EO)), (t_click + 0.3, P(1))], "rm-show")
ana_mark = pop(icon("pin", PX + 230, slot(0) + 16, 22, MUTED), t_mark, None, "rm-show")
# Os dois pinos acesos e a marca ao lado do nome ficam dentro da linha da Ana, que se move.
ana_row = moving(ana + ana_lit_g + ana_mark, a + 0.7, t_move, 2 * RH, END["a"])
bruno_row = moving(comment_row(PX, slot(1), "bruno"), a + 0.5, t_move, -RH, END["a"])
paulo_row = moving(comment_row(PX, slot(2), "paulo"), a + 0.6, t_move, -RH, END["a"])

# Cursor: chega ao pino da Ana (ainda embaixo), clica e some.
bx, by = PX + 108 + 3 * 44 + 10, slot(2) + 108
cursor_path = f'<path d="M0 0 L0 30 L8 23 L14 36 L20 33 L14 21 L25 21 Z" fill="{TEXT}" stroke="{BG}" stroke-width="2" stroke-linejoin="round"/>'
cursor = G(
    f'<g transform="translate({bx} {by})">{cursor_path}</g>',
    [
        (a + 1.3, P(0, tx=120, ty=-30, e=EO)),
        (a + 1.8, P(1, e=EIO)),
        (t_click + 0.5, P(1, e=EO)),
        (t_click + 0.8, P(0)),
    ],
    "rm-hide",
)
ripple = G(
    f'<circle cx="{bx - 2}" cy="{by - 2}" r="22" fill="none" stroke="{ACCENT}" stroke-width="3"/>',
    [(t_click, P(0, s=0.4, e=EO)), (t_click + 0.15, P(1, s=0.6, e=EO)), (t_click + 0.7, P(0, s=1.5))],
    "rm-hide",
)
a_cap = show(text(PX + PW / 2, PY + PH - 30, 22, MUTED, "Fixados no topo, na ordem de fixação", 400, "middle"), t_mark + 0.3, END["a"], ty=10)

# Cena B: o servidor avisa a tela de quem está com o item aberto.
b = SB
b_title = heading("Quem está com o", "item aberto vê na hora", "Sem sino e sem aviso:", "a lista se reordena", b, END["b"], size=40)
n1 = box(560, 140, 200, 96) + text(660, 180, 24, TEXT, "Paulo Teixeira", 700, "middle") + text(660, 212, 22, MUTED, "clica no pino", 400, "middle")
b_n1 = show(n1, b + 0.6, END["b"], "rm-hide", tx=-30)
b_put = show(arrow(764, 188, 846, 188, GREEN) + text(805, 170, 22, GREEN, "PUT", 700, "middle", True), b + 1.4, END["b"], "rm-hide", tx=-20)
srv = box(850, 130, 330, 116) + text(1015, 172, 28, TEXT, "servidor", 800, "middle") + text(1015, 204, 22, MUTED, "confere permissão,", 400, "middle") + text(1015, 232, 22, MUTED, "limite e grava", 400, "middle")
b_srv = show(srv, b + 1.8, END["b"], "rm-hide", tx=30)
hist = (
    box(560, 380, 290, 200)
    + text(585, 422, 24, TEXT, "Histórico", 800)
    + text(585, 470, 22, TEXT, "Paulo Teixeira", 700)
    + text(585, 502, 22, MUTED, "fixou um comentário")
)
b_hist_arrow = show(arrow(905, 250, 740, 374), b + 2.8, END["b"], "rm-hide", ty=-10)
b_hist = show(hist, b + 3.2, END["b"], "rm-hide", ty=20)
b_evt_arrow = show(arrow(1000, 250, 1000, 374, ACCENT), b + 3.6, END["b"], "rm-hide", ty=-10)
b_evt = show(text(1016, 308, 20, ACCENT, "WORK_ITEM_COMMENT_", 400, "start", True) + text(1016, 332, 20, ACCENT, "PIN_CHANGED", 400, "start", True), b + 3.8, END["b"], "rm-hide", tx=10)
screen = box(890, 380, 290, 200) + text(915, 422, 24, TEXT, "Tela de Bruno", 800)
b_screen = show(screen, b + 3.9, END["b"], "rm-hide", ty=20)


def mini(y, hot_=False):
    c = ACCENT if hot_ else RULE
    return (
        f'<circle cx="{930}" cy="{y + 14}" r="13" fill="{c}"/>'
        f'<rect x="{956}" y="{y + 2}" width="{170 if not hot_ else 120}" height="12" rx="6" fill="{c}" fill-opacity="{0.9 if hot_ else 1}"/>'
        f'<rect x="{956}" y="{y + 20}" width="{100}" height="10" rx="5" fill="{c}" fill-opacity="{0.6 if hot_ else 1}"/>'
        + (icon("pin", 1138, y + 5, 22, ACCENT) if hot_ else "")
    )


# A linha fixada some embaixo, as outras descem e ela aparece no topo: nada se cruza no caminho.
tm = b + 4.6
tail = [(END["b"], P(1, e=EO)), (END["b"] + 0.25, P(0))]
mini_hot_out = G(mini(440, True), [(b + 4.0, P(0, ty=92, e=EO)), (b + 4.4, P(1, ty=80)), (tm, P(1, ty=80, e=EO)), (tm + 0.25, P(0, ty=80))], "rm-hide")
mini_hot = G(mini(440, True), [(tm + 0.65, P(0, ty=10, e=EO)), (tm + 1.05, P(1))] + tail, "rm-hide")
mini_a = G(mini(480), [(b + 4.0, P(0, ty=-28, e=EO)), (b + 4.4, P(1, ty=-40)), (tm + 0.1, P(1, ty=-40, e=EIO)), (tm + 0.6, P(1))] + tail, "rm-hide")
mini_b = G(mini(520), [(b + 4.0, P(0, ty=-28, e=EO)), (b + 4.4, P(1, ty=-40)), (tm + 0.1, P(1, ty=-40, e=EIO)), (tm + 0.6, P(1))] + tail, "rm-hide")

# Cena C: o que a tela obedece.
c = SC
CY, CW, CH = 170, 340, 410
CXS = [80, 470, 860]
CARD_IN = [c + 0.8, c + 2.0, c + 3.2]


def card(x, title, cap1, cap2, tin):
    inner = (
        f'<rect x="{x}" y="{CY}" width="{CW}" height="{CH}" rx="24" fill="{BG}" stroke="{RULE}" stroke-width="2"/>'
        + text(x + 30, CY + 280, 34, TEXT, title, 800)
        + text(x + 30, CY + 322, 23, MUTED, cap1)
        + text(x + 30, CY + 352, 23, MUTED, cap2)
    )
    return G(inner, [(tin, P(0, ty=30, e=EO)), (tin + 0.6, P(1)), (END["c"], P(1, e=EO)), (FIM, P(0))], "rm-hide")


x1, x2, x3 = CXS
u1, u2, u3 = CARD_IN
art1 = (
    show(pill(x1 + 50, CY + 40, 240, 52, "canChangePin", ACCENT, 20, True), u1 + 0.5, END["c"], "rm-hide", ty=10)
    + show(arrow(x1 + 170, CY + 100, x1 + 170, CY + 150), u1 + 1.0, END["c"], "rm-hide")
    + pop(big_pin_button(x1 + 139, CY + 158, False), u1 + 1.4, END["c"], "rm-hide")
)
art2 = show(
    "".join(icon("pin", x2 + 50 + k * 64, CY + 55, 40, ACCENT) for k in range(3)),
    u2 + 0.5,
    END["c"],
    "rm-hide",
    ty=10,
) + pop(
    icon("pin", x2 + 50 + 3 * 64, CY + 55, 40, AMBER)
    + f'<path d="M{x2 + 50 + 3 * 64 - 6} {CY + 49} l52 52 m0 -52 l-52 52" stroke="{AMBER}" stroke-width="4" stroke-linecap="round"/>',
    u2 + 1.6,
    END["c"],
    "rm-hide",
)
art3 = (
    show(big_pin_button(x3 + 139, CY + 34, True), u3 + 0.5, END["c"], "rm-hide", ty=10)
    + show(arrow(x3 + 170, CY + 100, x3 + 170, CY + 146), u3 + 1.0, END["c"], "rm-hide")
    + pop(box(x3 + 60, CY + 152, 220, 70) + text(x3 + 170, CY + 195, 22, TEXT, "ordem por data", 600, "middle"), u3 + 1.5, END["c"], "rm-hide")
)
c_title = show(text(80, 112, 50, TEXT, "O que a tela obedece", 800), c + 0.1, END["c"], "rm-hide", tx=40, dur=0.6)
cards = (
    card(x1, "O servidor decide", "O pino só aparece quando", "o servidor diz que pode", u1)
    + card(x2, "Limite por item", "Padrão 3, de 1 a 10,", "definido pela organização", u2)
    + card(x3, "Desafixar", "O comentário volta à", "ordem por data", u3)
)

# Fechamento.
fim_l1 = show(text(640, 240, 60, TEXT, "Importante fica no topo.", 800, "middle"), FIM + 0.1, None, "rm-hide", tx=40, dur=0.6)
fim_l2 = show(text(640, 320, 52, ACCENT, "Um clique fixa, outro desafixa.", 800, "middle"), FIM + 0.9, None, "rm-hide", tx=40, dur=0.6)
fy = 460
sq = ""
for k in range(3):
    x = 420 + k * 90
    sq += f'<rect x="{x}" y="{fy}" width="56" height="56" rx="14" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-dasharray="8 6"/>'
sq += arrow(700, fy + 28, 790, fy + 28)
fim_row = show(sq, FIM + 1.4, None, "rm-hide")
fim_res = pop(f'<rect x="805" y="{fy - 4}" width="64" height="64" rx="16" fill="{ACCENT}"/>' + icon("pin", 821, fy + 12, 32, BG), FIM + 2.4, T + 1, "rm-hide")

out, style_slot, stage_slot = kit.svg_open(
    "Como fixar um comentário",
    "Animação em cinco cenas: um comentário sobe ao topo de uma lista; o clique no botão de pino de um comentário, no widget Comentários, "
    "leva o comentário da Ana Lima ao topo, com um pino ao lado do nome, e os outros descem, com a legenda fixados no topo, na ordem de "
    "fixação; o servidor recebe o PUT, grava o histórico Paulo Teixeira fixou um comentário e avisa pelo evento WORK_ITEM_COMMENT_PIN_CHANGED "
    "a tela de Bruno, que reordena a lista sozinha; a tela obedece ao que o servidor diz com canChangePin, ao limite por item, padrão 3 de 1 a "
    "10, e ao desafixar, que devolve o comentário à ordem por data; importante fica no topo, um clique fixa e outro desafixa.",
)
xml = kit.stage(
    [intro_list, intro_hot, intro_title, intro_sub, a_panel, a_title, paulo_row, bruno_row, ana_row, cursor, ripple, a_cap]
    + [b_title, b_n1, b_put, b_srv, b_hist_arrow, b_hist, b_evt_arrow, b_evt, b_screen, mini_b, mini_a, mini_hot_out, mini_hot]
    + [c_title, cards, art1, art2, art3]
    + [fim_row, fim_res, fim_l1, fim_l2]
)
kit.finish(out, style_slot, stage_slot, xml, sys.argv[1])
