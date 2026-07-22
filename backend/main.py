from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import glob
import os
import re

PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_IMAGENS = os.path.join(PASTA_BASE, "figurinhas")
SUPPORTED_EXTENSIONS = ("*.jpg", "*.jpeg", "*.png", "*.webp")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def listar_arquivos_imagem():
    arquivos = []
    for pattern in SUPPORTED_EXTENSIONS:
        arquivos.extend(glob.glob(os.path.join(PASTA_IMAGENS, pattern)))
    return sorted(arquivos)


def listar_figurinhas():
    figurinhas = []
    for arquivo in listar_arquivos_imagem():
        nome_arquivo = os.path.basename(arquivo)
        match = re.match(r"^(\d{2})-(.+)\.(jpg|jpeg|png|webp)$", nome_arquivo, re.IGNORECASE)
        if not match:
            continue

        id_figurinha = int(match.group(1))
        categoria = match.group(2)
        if categoria.isdigit() and len(categoria) == 4:
            categoria = categoria
        else:
            categoria = "Figurinhas"

        figurinhas.append(
            {
                "id": id_figurinha,
                "nome": f"Figurinha {id_figurinha:02d}",
                "categoria": categoria,
                "imagem_url": f"/figurinhas/{id_figurinha}/imagem",
            }
        )

    return sorted(figurinhas, key=lambda item: item["id"])


@app.get("/figurinhas")
def obter_lista_figurinhas():
    return listar_figurinhas()


@app.get("/figurinhas/{id}/imagem")
def obter_imagem(id: int):
    pattern = os.path.join(PASTA_IMAGENS, f"{id:02d}-*")
    arquivos = glob.glob(pattern)
    if not arquivos:
        raise HTTPException(status_code=404, detail="Imagem não encontrada")
    return FileResponse(arquivos[0])


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000)

