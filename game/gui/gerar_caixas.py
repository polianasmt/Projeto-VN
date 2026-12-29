from PIL import Image, ImageDraw

# Tamanho da sua caixa no jogo
w, h = 1600, 270

# 1. Abre o seu desenho novo sem cortar e sem distorcer
base = Image.open("textbox_desenho.png").convert("RGBA")
if base.size != (w, h):
    base = base.resize((w, h), Image.Resampling.LANCZOS)

# 2. Cria a máscara arredondada + transparência (220 = ~86% opaco, igual ao antes)
opacidade = 190  # baixe para 190 se quiser mais transparente, ou suba para 235
mask = Image.new("L", (w, h), 0)
mdraw = ImageDraw.Draw(mask)
mdraw.rounded_rectangle([0, 0, w - 1, h - 1], radius=32, fill=opacidade)

# Aplica a máscara respeitando o que já for transparente na sua imagem
_, _, _, alpha_original = base.split()
nova_alpha = Image.composite(mask, Image.new("L", (w, h), 0), alpha_original)
base.putalpha(nova_alpha)

# 3. Adiciona a bordinha fina dourada nos cantos arredondados
borda = Image.new("RGBA", (w, h), (0, 0, 0, 0))
bdraw = ImageDraw.Draw(borda)
bdraw.rounded_rectangle(
    [2, 2, w - 3, h - 3],
    radius=32,
    outline=(255, 204, 102, 240),  # dourado da borda
    width=4,
)

resultado = Image.alpha_composite(base, borda)
resultado.save("textbox.png")
print("Pronto! textbox.png atualizado com cantos arredondados e transparência.")