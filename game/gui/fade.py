from PIL import Image

img = Image.open("textbox_antigo.png").convert("RGBA")
w, h = img.size

fade_start = int(w * 0.01)   # 1% de cada ponta 100% invisível
fade_end = int(w * 0.08)     # fade suave até 20%

pixels = img.load()
for x in range(w):
    dist = min(x, w - 1 - x)

    if dist <= fade_start:
        factor = 0.0
    elif dist >= fade_end:
        factor = 1.0
    else:
        t = (dist - fade_start) / (fade_end - fade_start)
        factor = t * t * (3 - 2 * t)

    for y in range(h):
        r, g, b, a = pixels[x, y]

        # Protege a patinha rosa/dourada no canto inferior direito
        na_area_da_patinha = (x > w * 0.80 and y > h * 0.35)
        cor_da_patinha = (r - b > 35) or (r - g > 20)

        if na_area_da_patinha and cor_da_patinha:
            pixels[x, y] = (r, g, b, a)
        else:
            pixels[x, y] = (r, g, b, int(a * factor))

img.save("textbox.png")