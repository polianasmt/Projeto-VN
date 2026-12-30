transform centro:
    zoom 0.18
    xalign 0.5
    yalign 1.0

transform centro_teste:
    zoom 0.17
    yalign 1.0
    xalign 0.5
    ypos 0.85

define r = Character("Ryu", color="#41754a")    
define p = Character("Protagonista", color="#6e1414", image="protagonista")

# Imagens para o CENTRO da tela (sprites normais)
image protagonista normal = Transform("protagonista/protagonista.png", zoom=0.9)
image protagonista piscando = Transform("protagonista/protagonista_piscando.png", zoom=0.10)

# Imagens para o LADO da tela (sprites normais)
image side protagonista lado normal = Transform("protagonista/protagonista.png", zoom=0.10)
image side protagonista lado piscando = Transform("protagonista/protagonista_piscando.png", zoom=0.10)

image ryu normal = "ryu/ryu_normal.png"
image ryu piscando = "ryu/ryu_piscando.png"
image ryu sorrindo = "ryu/ryu_sorrindo.png"
image ryu piscando sorrindo = "ryu/ryu_sorrindo_piscando.png"
image ryu olhos fechados = "ryu/ryu_olhos_fechados.png"
image bg normal = "bg/bg.jpg"
image escritorio noite = "bg/escritorio_noite.png"

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.R
    play music "audio/BG2.mp3" volume 0.2
    scene escritorio noite:
        xysize (1920, 1080)
        fit "cover"
        
    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "ryu happy.png" to the images
    # directory.

    #show ryu normal at centro
    # These display lines of dialogue.R

    #r "Estou aprendendo a criar meu primeiro projeto no ren py"

    #r "Estou gostando muito de aprender a usar essa ferramenta, é muito fácil de usar e tem muitos recursos legais para criar jogos de visual novel."

    #show ryu piscando at centro


    #r "Meu nome é Ryu e eu sou um personagem de teste para este projeto. Eu estou feliz por estar aqui e espero que vocês gostem do meu jogo!"

    #hide ryu piscando

    #p piscando "Olá, Ryu! Eu sou a protagonista do jogo. Estou animada para jogar e conhecer mais sobre você."

    #show ryu piscando sorrindo at centro

    #r "teste de expressão"

    #show ryu olhos fechados at centro

    #r "teste de expressão"

    #p normal "teste de expressão"
    # This ends the game.

    "Era um dia comum de trabalho, meu expediente estava prestes a terminar. Eu estava ansiosa para ir para casa e descansar, mas antes disso, 
    precisava enfrentar a tempestade la fora."

    #show protagonista normal at centro_teste
    #with dissolve   

    #p "Preciso me apressar, não quero me molhar na chuva."

    p "lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."
    return
