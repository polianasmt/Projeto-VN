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
image parque chuva = "bg/parque_chuva.jpeg"

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.R
    play music "audio/BG2.mp3" volume 0.1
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

    p "Preciso me apressar, não quero me molhar na chuva."

    "Eu me preparei para sair do escritório, mas ao abrir a porta, fui surpreendida por uma chuva torrencial que caía lá fora. 
    A água escorria pelo meu rosto e minhas roupas ficaram encharcadas em questão de segundos."

    "E foi ai que lembrei que havia esquecido meu guarda-chuva em casa, e não havia dinheiro para pedir uma corrida, o unico valor na conta do banco seria para poder jantar algo hoje."
    
    p "Não acredito que esqueci de trazer meu guarda-chuva, agora vou me molhar toda."
    
    "Foi então que decidi colocar minha bolsa para proteger meu cabelo e correr para casa o mais rápido possível, pegando um atalho pelo caminho."


    scene parque chuva:
        xysize (1920, 1080)
        fit "cover"
    with dissolve
   
    "Eu normalmente nunca vinha por este caminho, mas naquele momento, parecia ser a melhor opção para chegar em casa mais rápido possível."
    "No entanto, enquanto passava pelo caminho estreito, ouvi um som estranho vindo de trás das arvores, eu normalmente não ligaria para isso, mas naquela hora, senti um calafrio pela espinha."
    "Parecia como se alguém estivesse em apuros, e eu não podia simplesmente ignorar. Então, como já estava encharcada e não tinha nada a perder decidi investigar."
    
    show parque chuva:
        xysize (1920, 1080)
        fit "cover"
        align (1.0, 0.7)  # (x, y) -> foco no topo/centro (ajuste conforme as árvores)
        zoom 1.0
        ease 1.5 zoom 2.0 # em 2 segundos, dá zoom de 1.4x

    p "..."

    "Eu me aproximei das árvores e vi uma figura caída no chão, parecia estar ferida. Eu corri até ela e percebi que era um gatinho, mesmo após eu me aproximar ele continuou miando alto."
    "Ele era um gato bem peculiar, tinha pelos cor laranja mas quase que branco, pelo curto e o mais curioso de tudo tinha duas caudas!"

    p "Ah não, você não parece bem amiguinho...O que eu faço agora?"

    "Olhei ao redor, procurando por algum tipo de ajuda, mas não havia ninguém por perto. Então, decidi tirar o meu casaco e enrolar nele, para protege-lo da chuva. Eu o peguei com cuidado e percebi que estava tremendo."
    "Eu sabia que precisava levá-lo para casa e cuidar dele, mas não sabia como iria fazer isso, nunca tinha tido um animal de estimação antes."

    return
