import os
import difflib
import webbrowser

def titulo(texto):

    print("\n" + "=" * 35)
    print(texto.center(35))
    print("=" * 35)

# =========================
# CRIAR ARQUIVOS AUTOMATICAMENTE
# =========================

arquivos = [
    "usuarios.txt",
    "videos.txt",
    "curtidas.txt",
    "favoritos.txt"
]

for arquivo in arquivos:
    if not os.path.exists(arquivo):
        open(arquivo, "w").close()

# =========================
# CADASTRAR VIDEOS INICIAIS
# =========================

with open("videos.txt", "r") as arquivo:
    conteudo = arquivo.read()

if conteudo == "":
    with open("videos.txt", "a") as arquivo:
        arquivo.write("1;Breaking Bad;Serie;9.5\n")
        arquivo.write("2;Interestelar;Filme;9.0\n")
        arquivo.write("3;Dark;Serie;8.8\n")
        arquivo.write("4;The Office;Serie;8.7\n")
        arquivo.write("5;Vingadores Ultimato;Filme;8.9\n")

# =========================
# CADASTRO
# =========================

def cadastrar():

    usuario = input("Digite o usuario: ")
    senha = input("Digite a senha: ")

    with open("usuarios.txt", "r") as arquivo:
        for linha in arquivo:
            dados = linha.strip().split(";")

            if usuario == dados[0]:
                print("Usuario ja existe.")
                return

    with open("usuarios.txt", "a") as arquivo:
        arquivo.write(usuario + ";" + senha + "\n")

    print("Usuario cadastrado com sucesso!")

# =========================
# LOGIN
# =========================

def login():

    usuario = input("Usuario: ")
    senha = input("Senha: ")

    with open("usuarios.txt", "r") as arquivo:

        for linha in arquivo:

            dados = linha.strip().split(";")

            usuario_arquivo = dados[0]
            senha_arquivo = dados[1]

            if usuario == usuario_arquivo and senha == senha_arquivo:
                print("Login realizado com sucesso!")
                menu_usuario(usuario)
                return

    print("Usuario ou senha incorretos.")

# =========================
# BUSCAR VIDEOS
# =========================

def buscar_videos():

    busca = input("Digite o nome do video: ").lower()

    videos_encontrados = []

    with open("videos.txt", "r") as arquivo:

        for linha in arquivo:

            dados = linha.strip().split(";")

            id_video = dados[0]
            nome = dados[1]
            tipo = dados[2]
            nota = dados[3]

            similaridade = difflib.SequenceMatcher(
                None,
                busca,
                nome.lower()
            ).ratio()

            if busca in nome.lower() or similaridade > 0.5:

                videos_encontrados.append([
                    id_video,
                    nome,
                    tipo,
                    nota,
                    similaridade
                ])

    if len(videos_encontrados) == 0:
        print("Nenhum video encontrado.")

    else:

        print("\n=== VIDEOS ENCONTRADOS ===")

        for video in videos_encontrados:

            print("\nID:", video[0])
            print("Nome:", video[1])
            print("Tipo:", video[2])
            print("Nota:", video[3])

# =========================
# CURTIR VIDEO
# =========================

def curtir_video(usuario):

    nome_video = input("Digite o nome do video: ").lower()
    id_video = input("Digite o ID do video: ")

    video_encontrado = False

    with open("videos.txt", "r") as videos:

        for linha in videos:

            dados = linha.strip().split(";")

            id_arquivo = dados[0]
            nome_arquivo = dados[1].lower()

            if id_video == id_arquivo and nome_video == nome_arquivo:

                video_encontrado = True
                break

    if video_encontrado == False:
        print("ERRO: Nome e ID nao pertencem ao mesmo video.")
        return

    with open("curtidas.txt", "r") as arquivo:

        for linha in arquivo:

            dados = linha.strip().split(";")

            if usuario == dados[0] and id_video == dados[1]:
                print("Voce ja curtiu esse video.")
                return

    with open("curtidas.txt", "a") as arquivo:
        arquivo.write(usuario + ";" + id_video + "\n")

    print("Video curtido com sucesso!")

# =========================
# DESCURTIR VIDEO
# =========================

def descurtir_video(usuario):

    id_video = input("Digite o ID do video para descurtir: ")

    novas_linhas = []

    removido = False

    with open("curtidas.txt", "r") as arquivo:

        for linha in arquivo:

            dados = linha.strip().split(";")

            if usuario == dados[0] and id_video == dados[1]:
                removido = True
            else:
                novas_linhas.append(linha)

    with open("curtidas.txt", "w") as arquivo:

        for linha in novas_linhas:
            arquivo.write(linha)

    if removido:
        print("Curtida removida.")
    else:
        print("Voce nao curtiu esse video.")

# =========================
# VER CURTIDAS
# =========================

def ver_curtidas(usuario):

    print("\n=== SUAS CURTIDAS ===")

    encontrou = False

    with open("curtidas.txt", "r") as curtidas:

        for linha_curtida in curtidas:

            dados_curtida = linha_curtida.strip().split(";")

            user = dados_curtida[0]
            id_video = dados_curtida[1]

            if usuario == user:

                with open("videos.txt", "r") as videos:

                    for linha_video in videos:

                        dados_video = linha_video.strip().split(";")

                        if id_video == dados_video[0]:

                            print(dados_video[1])

                            encontrou = True

    if encontrou == False:
        print("Nenhuma curtida encontrada.")

# =========================
# ADICIONAR FAVORITO
# =========================

def adicionar_favorito(usuario):

    nome_lista = input("Nome da lista: ")
    id_video = input("ID do video: ")

    with open("favoritos.txt", "a") as arquivo:
        arquivo.write(usuario + ";" + nome_lista + ";" + id_video + "\n")

    print("Video adicionado aos favoritos!")

# =========================
# VER FAVORITOS
# =========================

def ver_favoritos(usuario):

    print("\n=== FAVORITOS ===")

    encontrou = False

    with open("favoritos.txt", "r") as favoritos:

        for linha in favoritos:

            dados = linha.strip().split(";")

            user = dados[0]
            lista = dados[1]
            id_video = dados[2]

            if usuario == user:

                with open("videos.txt", "r") as videos:

                    for linha_video in videos:

                        dados_video = linha_video.strip().split(";")

                        if id_video == dados_video[0]:

                            print("\nLista:", lista)
                            print("Video:", dados_video[1])

                            encontrou = True

    if encontrou == False:
        print("Nenhum favorito encontrado.")

# =========================
# MENU DO USUARIO
# =========================

def ver_trailer():

    nome_video = input("Digite o nome do video: ").lower()

    encontrou = False

    with open("videos.txt", "r") as arquivo:

        for linha in arquivo:

            if linha.strip() == "":
                continue

            dados = linha.strip().split(";")

            id_arquivo = dados[0]
            nome = dados[1]
            link = dados[4]

            if nome_video == nome.lower():

                print("\nAbrindo trailer de:", nome)

                webbrowser.open(link)

                encontrou = True
                break

    if encontrou == False:
        print("Video nao encontrado.")


def menu_usuario(usuario):

    while True:

        titulo("FEItv")
        print("[1] Buscar videos")
        print("[2] Curtir video")
        print("[3] Descurtir video")
        print("[4] Ver curtidas")
        print("[5] Adicionar favorito")
        print("[6] Ver favoritos")
        print("[7] Ver trailer")
        print("[8] Logout")

        opcao = input("Escolha: ")

        if opcao == "1":
            buscar_videos()

        elif opcao == "2":
            buscar_videos()
            curtir_video(usuario)

        elif opcao == "3":
            ver_curtidas(usuario)
            descurtir_video(usuario)

        elif opcao == "4":
            ver_curtidas(usuario)

        elif opcao == "5":
            buscar_videos()
            adicionar_favorito(usuario)

        elif opcao == "6":
            ver_favoritos(usuario)

        elif opcao == "7":
            ver_trailer()

        elif opcao == "8":
            print("Logout realizado.")
            break

        else:
            print("Opcao invalida.")

# =========================
# MENU PRINCIPAL
# =========================

def menu_principal():

    while True:

        titulo("FEItv")
        print("[1] Cadastrar")
        print("[2] Login")
        print("[3] Sair")

        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
            cadastrar()

        elif opcao == "2":
            login()

        elif opcao == "3":
            print("Programa encerrado.")
            break

        else:
            print("Opcao invalida.")

# =========================
# INICIAR SISTEMA
# =========================

menu_principal()