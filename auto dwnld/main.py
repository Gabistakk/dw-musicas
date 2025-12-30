import os
import time
import json
import subprocess

# Carregar músicas de um arquivo JSON
def carregar_musicas(caminho_arquivo):
    if not os.path.exists(caminho_arquivo):
        print(f"Arquivo {caminho_arquivo} não encontrado.")
        return []

    with open(caminho_arquivo, 'r', encoding='utf-8') as f:
        musicas = json.load(f)

    # Remover músicas duplicadas
    musicas_unicas = list(dict.fromkeys(musicas))
    return musicas_unicas

def baixar_musica(nome_musica):
    print(f"\nProcurando: {nome_musica}")

    comando = [
        "yt-dlp",
        f"scsearch1:{nome_musica}",
        "--extract-audio",
        "--audio-format", "mp3",
        "-o", f"downloads/%(title)s.%(ext)s"
    ]

    try:
        subprocess.run(comando, check=True)
        print(f"Download finalizado para: {nome_musica}")
    except subprocess.CalledProcessError:
        print(f"Erro ao baixar: {nome_musica}")

if __name__ == "__main__":
    if not os.path.exists("downloads"):
        os.makedirs("downloads")

    caminho_json = "musicas.json"
    musicas = carregar_musicas(caminho_json)

    for musica in musicas:
        baixar_musica(musica)
        time.sleep(2)
