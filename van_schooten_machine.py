"""
Van Schooten Parabola Machine — Full Linkage with Mechanics Panel
=================================================================
Drag the slider to move E along the rail (both sides of F).
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.widgets import Slider

# ── geometry ──────────────────────────────────────────────────────────────────
RAIL_Y      = 8.0
F           = (0.0, RAIL_Y)
ARM_LEN     = 4.0
A           = (0.0, RAIL_Y - ARM_LEN)   # (0, 4)
DIRECTRIX_Y = A[1]                       # 4.0
FOCUS_Y     = 0.0
FOCUS       = (0.0, FOCUS_Y)
VERTEX_Y    = (FOCUS_Y + DIRECTRIX_Y) / 2.0   # 2.0
P_PARAM     = VERTEX_Y - FOCUS_Y              # 2.0
E_MAX       = 10.0
K_BELOW_Y   = -1.5


def compute_positions(e):
    B = (e, DIRECTRIX_Y)
    if abs(e) < 1e-9:
        return B, (0.0, VERTEX_Y), (0.0, K_BELOW_Y)
    disc = 32.0 ** 2 + 4 * (e ** 2) * 16.0
    t = (-32.0 + np.sqrt(disc)) / (2 * e ** 2)
    D = (t * e, DIRECTRIX_Y * t)
    K = (K_BELOW_Y / DIRECTRIX_Y * e, K_BELOW_Y)
    return B, D, K


# ── static parabola ───────────────────────────────────────────────────────────
xs_par = np.linspace(-3.8, 3.8, 600)
ys_par = VERTEX_Y - xs_par ** 2 / (4 * P_PARAM)

# ── figure ────────────────────────────────────────────────────────────────────
# Layout (all in figure-fraction coordinates):
#   Slider strip  : bottom=0.03  height=0.05   → top=0.08
#   Diagram axes  : bottom=0.10  height=0.88   → top=0.98
#   Right panel   : bottom=0.03  height=0.95   → top=0.98
#   Diagram width : left=0.02  width=0.57      → right=0.59
#   Right panel   : left=0.61  width=0.38      → right=0.99

fig = plt.figure(figsize=(16, 12))
fig.patch.set_facecolor('#f0efe8')

# ── slider (placed FIRST so it is never obscured by later axes) ───────────────
ax_sl = fig.add_axes([0.05, 0.02, 0.52, 0.05])
ax_sl.set_facecolor('#dddcd4')
e0     = 5.0
slider = Slider(ax_sl, 'E  ←  left of F  |  right of F  →',
                -E_MAX, E_MAX, valinit=e0, color='#BA7517')
slider.label.set_fontsize(9)
slider.valtext.set_fontsize(9)

# ── diagram axes ──────────────────────────────────────────────────────────────
ax = fig.add_axes([0.02, 0.12, 0.57, 0.86])
ax.set_xlim(-8.2, 8.2)
ax.set_ylim(-2.6, RAIL_Y + 1.0)
# aspect not forced — let axes fill allocated space
ax.set_facecolor('#f8f7f2')
ax.grid(True, color='#d0cfc8', linewidth=0.4, linestyle='--')
ax.set_title('Van Schooten Parabola Machine  (1657)',
             fontsize=13, fontweight='500', pad=8)

# static elements
ax.axhline(RAIL_Y,      color='#185FA5', linewidth=5,   zorder=2)
ax.axhline(DIRECTRIX_Y, color='#185FA5', linewidth=1.0, linestyle='--',
           alpha=0.45,  zorder=2)
ax.axvline(0.0, color='#bbb', linewidth=0.7, linestyle=':', alpha=0.5, zorder=1)
ax.text(-8.0, RAIL_Y + 0.22,      'Rail',      color='#185FA5', fontsize=8)
ax.text(-8.0, DIRECTRIX_Y + 0.15, 'Directrix', color='#185FA5', fontsize=7, alpha=0.75)

ax.plot(xs_par, ys_par, color='#7F77DD', linewidth=2.4, zorder=3)

# K groove shadow
ax.plot([0, 0], [K_BELOW_Y - 0.4, FOCUS_Y - 0.3],
        '-', color='#555', linewidth=6, alpha=0.18, zorder=2, solid_capstyle='butt')

# Fixed points
ax.plot(*F, 'o', color='#BA7517', markersize=14, zorder=7,
        markeredgecolor='white', markeredgewidth=2)
ax.text(F[0] + 0.2, F[1] + 0.25, 'F', color='#BA7517', fontsize=11, fontweight='500')

ax.plot(*A, 's', color='#BA7517', markersize=10, zorder=7,
        markeredgecolor='white', markeredgewidth=1.5)
ax.text(A[0] - 0.25, A[1] - 0.4, 'A', color='#BA7517', fontsize=11,
        fontweight='500', ha='right')

ax.plot([F[0], A[0]], [F[1], A[1]], '-', color='#BA7517',
        linewidth=5, alpha=0.55, zorder=4, solid_capstyle='round')

ax.plot(*FOCUS, '*', color='#E24B4A', markersize=20, zorder=7)
ax.text(FOCUS[0] + 0.25, FOCUS[1] - 0.45, 'I', color='#E24B4A',
        fontsize=11, fontweight='500')

ax.plot(0, VERTEX_Y, 'D', color='#7F77DD', markersize=8, zorder=6)
ax.text(0.18, VERTEX_Y + 0.18, 'vertex', color='#7F77DD', fontsize=7)

# ── dynamic elements ──────────────────────────────────────────────────────────
B0, D0, K0 = compute_positions(e0)

[e_dot]    = ax.plot([e0], [RAIL_Y], 'o', color='#BA7517', markersize=14,
                     zorder=7, markeredgecolor='white', markeredgewidth=2)
e_lbl      = ax.text(e0, RAIL_Y + 0.25, 'E', color='#BA7517',
                     fontsize=11, fontweight='500', ha='center')

[rod_eb]   = ax.plot([e0, B0[0]], [RAIL_Y, B0[1]], '-', color='#BA7517',
                     linewidth=5, alpha=0.55, zorder=4, solid_capstyle='round')
[rod_ab]   = ax.plot([A[0], B0[0]], [A[1], B0[1]], '-', color='#BA7517',
                     linewidth=3.5, alpha=0.45, zorder=4, solid_capstyle='round')

[b_dot]    = ax.plot([B0[0]], [B0[1]], 'o', color='#BA7517', markersize=10,
                     zorder=7, markeredgecolor='white', markeredgewidth=1.5)
b_lbl      = ax.text(B0[0] + 0.2, B0[1] + 0.2, 'B', color='#BA7517',
                     fontsize=11, fontweight='500')

[arm_line] = ax.plot([K0[0], B0[0]], [K0[1], B0[1]], '-', color='#5a3e00',
                     linewidth=4, alpha=0.65, zorder=5, solid_capstyle='round')

[k_dot]    = ax.plot([K0[0]], [K0[1]], 's', color='#5a3e00', markersize=11,
                     zorder=7, markeredgecolor='white', markeredgewidth=1.5)
k_lbl      = ax.text(K0[0] + 0.2, K0[1] - 0.35, 'K', color='#5a3e00',
                     fontsize=11, fontweight='500')

[str_id]   = ax.plot([FOCUS[0], D0[0]], [FOCUS[1], D0[1]], '-',
                     color='#3B6D11', linewidth=2.5, zorder=6)
[dot_v]    = ax.plot([D0[0], D0[0]], [D0[1], DIRECTRIX_Y], ':',
                     color='#185FA5', linewidth=1.8, alpha=0.85, zorder=5)
[dot_h]    = ax.plot([D0[0], 0.0], [DIRECTRIX_Y, DIRECTRIX_Y], ':',
                     color='#888', linewidth=1.2, alpha=0.5, zorder=5)

[d_dot]    = ax.plot([D0[0]], [D0[1]], 'o', color='#7F77DD', markersize=16,
                     zorder=8, markeredgecolor='white', markeredgewidth=2.5)
d_lbl      = ax.text(D0[0] + 0.25, D0[1] - 0.45, 'D', color='#7F77DD',
                     fontsize=11, fontweight='500')

# ── right panel ───────────────────────────────────────────────────────────────
pax = fig.add_axes([0.61, 0.02, 0.38, 0.96])
pax.set_facecolor('#eeede4')
pax.set_xlim(0, 1); pax.set_ylim(0, 1); pax.axis('off')

pax.text(0.5, 0.988, 'Component guide', fontsize=10, fontweight='500',
         color='#333', ha='center', va='top', transform=pax.transAxes)
pax.plot([0.02, 0.98], [0.980, 0.980], '-', color='#bbb', linewidth=0.5,
         transform=pax.transAxes)

# Each card: label, colour, 3 bullet lines (tag, text), live_key
CARDS = [
    ('Rail',                '#185FA5', [
        ('Physical',  'Hardwood beam fixed to wall or frame.'),
        ('Geometric', 'Defines the directrix — the reference line'),
        ('Math',      'Directrix y = {:.1f}  (fixed)'.format(DIRECTRIX_Y)),
    ], None),
    ('F — fixed pivot',     '#BA7517', [
        ('Physical',  'Brass pin screwed through rail, immovable.'),
        ('Geometric', 'Anchor of the parallelogram; axis of symmetry.'),
        ('Math',      'F = (0, {:.1f})  always'.format(RAIL_Y)),
    ], None),
    ('E — sliding runner',  '#BA7517', [
        ('Physical',  'Brass block gripping the rail; pushed by hand.'),
        ('Geometric', 'Upper-right corner of the parallelogram.'),
        ('Math',      'x(E) = slider value →'),
    ], 'E'),
    ('FA — fixed rod',      '#BA7517', [
        ('Physical',  'Rigid wooden rod, pinned top and bottom.'),
        ('Geometric', 'Left side of parallelogram; never moves.'),
        ('Math',      'Length FA = {:.1f}  (= ARM_LEN)'.format(ARM_LEN)),
    ], None),
    ('A — fixed lower pivot','#BA7517', [
        ('Physical',  'Brass pivot set into the frame at fixed height.'),
        ('Geometric', 'Forces B to always sit at directrix height.'),
        ('Math',      'A = (0, {:.1f})  immovable'.format(A[1])),
    ], None),
    ('EB — moving rod',     '#BA7517', [
        ('Physical',  'Rigid rod equal to FA, travels with E.'),
        ('Geometric', 'Right side of parallelogram; keeps B below E.'),
        ('Math',      'B position →'),
    ], 'B'),
    ('AB — horizontal rod', '#BA7517', [
        ('Physical',  'Rod hinged at A and B; stays horizontal.'),
        ('Geometric', 'Bottom of parallelogram; B glides at fixed height.'),
        ('Math',      '|AB| = |EF| →'),
    ], 'AB'),
    ('BDK — diagonal arm',  '#5a3e00', [
        ('Physical',  'Long wooden rod pinned at B, through ring I, foot K.'),
        ('Geometric', 'Ring at I forces arm to always pass through focus.'),
        ('Math',      'Arm tilt →'),
    ], 'arm'),
    ('I — focus ring',      '#E24B4A', [
        ('Physical',  'Brass ring fixed to frame; arm slides through it.'),
        ('Geometric', 'Geometric focus of the parabola.'),
        ('Math',      'I = (0, {:.1f})  fixed'.format(FOCUS_Y)),
    ], None),
    ('K — sliding foot',    '#5a3e00', [
        ('Physical',  'Block at arm base, constrained to vertical groove.'),
        ('Geometric', 'Forces arm to rotate about I as B moves.'),
        ('Math',      'K position →'),
    ], 'K'),
    ('D — pen point',       '#534AB7', [
        ('Physical',  'Pen clamped to arm between I and B; rests on paper.'),
        ('Geometric', 'Where dist(D,I) = dist(D, directrix) — always.'),
        ('Math',      'D position / distances →'),
    ], 'D'),
]

N       = len(CARDS)
CARD_H  = 0.975 / N      # each card gets an equal slice of panel height
live_texts = {}

for i, (label, col, lines, live_key) in enumerate(CARDS):
    y_top = 0.978 - i * CARD_H
    y_bot = y_top - CARD_H + 0.003

    # coloured left bar
    pax.plot([0.015, 0.015], [y_bot, y_top - 0.002],
             '-', color=col, linewidth=4,
             transform=pax.transAxes, solid_capstyle='butt')

    # card background
    rect = plt.Rectangle((0.022, y_bot), 0.972, CARD_H - 0.004,
                          facecolor='#f8f7f2', edgecolor='#ddd',
                          linewidth=0.4, transform=pax.transAxes)
    pax.add_patch(rect)

    # label
    pax.text(0.035, y_top - 0.004, label,
             fontsize=7.0, fontweight='500', color=col,
             va='top', transform=pax.transAxes)

    # three body lines
    line_gap = (CARD_H * 0.60) / 3
    for j, (tag, body) in enumerate(lines):
        y_line = y_top - 0.016 - j * line_gap
        pax.text(0.038, y_line, tag + ':',
                 fontsize=5.8, color='#888', fontweight='500',
                 va='top', transform=pax.transAxes)
        pax.text(0.170, y_line, body,
                 fontsize=5.8, color='#333',
                 va='top', transform=pax.transAxes)

    # live value (right-aligned, bottom of card)
    if live_key:
        lv = pax.text(0.97, y_bot + 0.003, '',
                      fontsize=6.2, color=col, fontweight='500',
                      ha='right', va='bottom', transform=pax.transAxes)
        live_texts[live_key] = lv

# ── update ────────────────────────────────────────────────────────────────────
def update(val):
    e       = slider.val
    B, D, K = compute_positions(e)

    e_dot.set_data([e], [RAIL_Y])
    e_lbl.set_position((e, RAIL_Y + 0.25)); e_lbl.set_ha('center')

    rod_eb.set_data([e, B[0]], [RAIL_Y, B[1]])
    rod_ab.set_data([A[0], B[0]], [A[1], B[1]])

    b_dot.set_data([B[0]], [B[1]])
    b_lbl.set_position((B[0] + 0.2, B[1] + 0.2))

    arm_line.set_data([K[0], B[0]], [K[1], B[1]])

    k_dot.set_data([K[0]], [K[1]])
    k_lbl.set_position((K[0] + (0.2 if K[0] >= 0 else -0.6), K[1] - 0.35))

    str_id.set_data([FOCUS[0], D[0]], [FOCUS[1], D[1]])
    dot_v.set_data([D[0], D[0]], [D[1], DIRECTRIX_Y])
    dot_h.set_data([D[0], 0.0], [DIRECTRIX_Y, DIRECTRIX_Y])

    d_dot.set_data([D[0]], [D[1]])
    d_lbl.set_position((D[0] + 0.25, D[1] - 0.45))

    fp  = np.hypot(D[0], D[1] - FOCUS_Y)
    pq  = DIRECTRIX_Y - D[1]

    live_texts['E'].set_text(  f'x = {e:+.2f}')
    live_texts['B'].set_text(  f'({B[0]:.2f}, {DIRECTRIX_Y:.1f})  ← fixed height')
    live_texts['AB'].set_text( f'length = {abs(e):.2f}')
    live_texts['arm'].set_text(f'tilt = {np.degrees(np.arctan2(B[1]-FOCUS_Y, B[0])):.1f}°')
    live_texts['K'].set_text(  f'({K[0]:.2f}, {K[1]:.2f})')
    live_texts['D'].set_text(  f'({D[0]:.3f}, {D[1]:.3f})  ID={fp:.3f}  ↕={pq:.3f}')

    fig.canvas.draw_idle()

slider.on_changed(update)
update(e0)
plt.show()
