"""Gera o icone da Calculadora de Markup."""
from PIL import Image, ImageDraw, ImageFont
import os

SIZES = [16, 32, 48, 64, 128, 256]

def make_icon(size):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    pad = size * 0.06
    r = size * 0.18  # raio dos cantos

    # Fundo arredondado
    draw.rounded_rectangle(
        [pad, pad, size - pad, size - pad],
        radius=r,
        fill="#0d1b2a",
    )

    # Borda sutil
    draw.rounded_rectangle(
        [pad, pad, size - pad, size - pad],
        radius=r,
        outline="#2ec4b6",
        width=max(1, size // 48),
    )

    cx, cy = size / 2, size / 2

    # Linha diagonal (barra do %)
    lw = max(1, size // 20)
    offset = size * 0.22
    draw.line(
        [cx - offset, cy + offset, cx + offset, cy - offset],
        fill="#2ec4b6",
        width=lw,
    )

    # Circulo superior esquerdo
    cr = size * 0.10
    draw.ellipse(
        [cx - offset - cr, cy + offset - cr,
         cx - offset + cr, cy + offset + cr],
        fill="#2ec4b6",
    )

    # Circulo inferior direito
    draw.ellipse(
        [cx + offset - cr, cy - offset - cr,
         cx + offset + cr, cy - offset + cr],
        fill="#2ec4b6",
    )

    # "R$" pequeno embaixo
    if size >= 64:
        font_size = max(8, size // 7)
        try:
            font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", font_size)
        except Exception:
            font = ImageFont.load_default()

        text = "R$"
        bbox = draw.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        tx = cx - tw / 2
        ty = size - pad - th - size * 0.06
        draw.text((tx, ty), text, fill="#2ec4b6aa", font=font)

    return img


def main():
    out = os.path.join(os.path.dirname(__file__), "icon.ico")
    frames = [make_icon(s) for s in SIZES]
    frames[0].save(
        out,
        format="ICO",
        sizes=[(s, s) for s in SIZES],
        append_images=frames[1:],
    )
    print(f"Icone salvo em: {out}")


if __name__ == "__main__":
    main()
