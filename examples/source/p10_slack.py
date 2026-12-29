"""10 Abstract art poster. Mode: geometric and abstract.
Rule: every tile is a quarter turn. The ring thins row by row, as a tide drains, and one diagonal refuses."""
from common import *

BG, OX, TANG, SKY, INK = "#FFF4DF", "#FF3D7F", "#FF8A1A", "#35B8FF", "#3B22C4"
d = Doc(1080, 1350, "Slack Water", "Quarter circles on a grid. Rings are solid at the top and thin to lines at the bottom, except for one stubborn diagonal.")
d.background(BG)
S, X, Y = 150, 90, 90
with d.group("tide-grid"):
    big = {(1, 1), (4, 3)}
    skip = {(c + i, r + j) for c, r in big for i in (0, 1) for j in (0, 1)}
    for r in range(7):
        for c in range(6):
            if (c, r) in skip and (c, r) not in big:
                continue
            k = 2 if (c, r) in big else 1
            x, y, L = X + c * S, Y + r * S, S * k
            q = (r * r + c * (r + 1) + c // 2) % 4
            cx, cy = [(x, y), (x + L, y), (x + L, y + L), (x, y + L)][q]
            hold = (r + c) == 6 or k == 2
            inner = 0 if hold and k == 1 else L * [0, .22, .42, .58, .72, .82, .9][r]
            col = [OX, SKY, INK, TANG][(c + 2 * r + (r * c) % 3) % 4] if not hold else (TANG if k == 1 else OX)
            with d.group(f"tile-r{r+1}-c{c+1}"):
                if k == 2:
                    for m, (a, b) in enumerate(((.8, 1), (.5, .68), (0, .36))):
                        d.path(arc_ring(cx, cy, L * a, L * b, q * 90, q * 90 + 90), [OX, SKY, INK][m], id=f"tile-r{r+1}-c{c+1}-ring-{m+1}")
                else:
                    d.path(arc_ring(cx, cy, inner, L, q * 90, q * 90 + 90), col, id=f"tile-r{r+1}-c{c+1}-turn")
                    if r > 2 and not hold:
                        d.path(arc_ring(cx, cy, 0, L * (.34 - .04 * (r - 3)), q * 90, q * 90 + 90), INK if col != INK else TANG, id=f"tile-r{r+1}-c{c+1}-stone")
with d.group("typography"):
    d.text(90, 1262, "Slack Water", 64, INK, "Instrument Serif", id="title", tracking=-.01)
save(d, "10-abstract-slack-water")
