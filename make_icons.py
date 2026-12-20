# Desenha os ícones do app (livro aberto sobre fundo lápis-lazúli, com a faixa da linha do tempo).
import sys
from pathlib import Path
from PIL import Image, ImageDraw

LAPIS = (31, 59, 143)
CORAL = (255, 90, 60)
WHITE = (255, 255, 255)
STRIPES = [(138, 111, 209), (201, 135, 58), (196, 81, 63), (93, 127, 58), (47, 143, 122), (44, 127, 184), (224, 74, 58), (63, 111, 216)]

def draw(size, safe):
    S = size * 4  # desenha grande e reduz, para bordas suaves
    im = Image.new("RGB", (S, S), LAPIS)
    d = ImageDraw.Draw(im)
    m = S * (1 - safe) / 2          # margem da área segura
    w = S - 2 * m
    cx = S / 2
    top, bot = m + w * 0.14, m + w * 0.70
    # páginas do livro aberto
    d.polygon([(cx, top + w * .06), (m + w * .06, top), (m + w * .06, bot), (cx, bot + w * .06)], fill=WHITE)
    d.polygon([(cx, top + w * .06), (S - m - w * .06, top), (S - m - w * .06, bot), (cx, bot + w * .06)], fill=(232, 236, 248))
    d.line([(cx, top + w * .06), (cx, bot + w * .06)], fill=LAPIS, width=max(2, int(w * .018)))
    # linhas de texto
    for k in range(4):
        y = top + w * (.17 + k * .11)
        d.line([(m + w * .15, y), (cx - w * .07, y + w * .02)], fill=(160, 172, 205), width=max(2, int(w * .022)))
        d.line([(cx + w * .07, y + w * .02), (S - m - w * .15, y)], fill=(160, 172, 205), width=max(2, int(w * .022)))
    # faixa da linha do tempo
    y0, y1 = m + w * .80, m + w * .88
    x0, x1 = m + w * .06, S - m - w * .06
    step = (x1 - x0) / len(STRIPES)
    for i, c in enumerate(STRIPES):
        d.rectangle([x0 + i * step, y0, x0 + (i + 1) * step - w * .006, y1], fill=c)
    d.rectangle([x0 + step * 2.6, y0 - w * .03, x0 + step * 2.6 + w * .02, y1 + w * .03], fill=WHITE)
    return im.resize((size, size), Image.LANCZOS)

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
draw(192, .86).save(out / "icon-192.png")
draw(512, .86).save(out / "icon-512.png")
draw(512, .68).save(out / "icon-maskable-512.png")
draw(180, .86).save(out / "apple-touch-icon.png")
draw(48, .9).save(out / "favicon-48.png")
print("ícones em", out)
