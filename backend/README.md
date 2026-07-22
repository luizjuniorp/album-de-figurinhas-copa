# Backend de Figurinhas

Este projeto é um backend em Python com FastAPI para servir imagens de figurinhas através de uma API simples.

## Funcionalidades

- Lista as figurinhas disponíveis
- Serve imagens individualmente por ID
- Suporta CORS para uso com frontend
- Leitura automática de imagens da pasta `figurinhas`

## Estrutura do projeto

```text
backend/
├── main.py
├── figurinhas/
│   ├── 01-1958.jpeg
│   ├── 02-1958.jpeg
│   └── ...
├── tests/
│   └── test_main.py
└── README.md
```

## Requisitos

- Python 3.10+
- FastAPI
- Uvicorn

## Instalação no Windows

1. Entre na pasta do backend:

```cmd
cd c:\caminho\para\o\projeto\backend
```

2. Crie um ambiente virtual:

```cmd
py -m venv .venv
```

3. Ative o ambiente virtual:

No CMD:

```cmd
.venv\Scripts\activate.bat
```

No PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Se o PowerShell bloquear a execução, use:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

4. Instale as dependências:

```cmd
pip install fastapi uvicorn
```

## Executando o projeto

Na pasta do backend, execute:

```cmd
.venv\Scripts\python.exe main.py
```

O servidor será iniciado em:

```text
http://localhost:8000
```

## Endpoints

### Listar figurinhas

```http
GET /figurinhas
```

Retorna a lista de figurinhas com os IDs e URLs das imagens.

### Buscar imagem

```http
GET /figurinhas/{id}/imagem
```

Exemplo:

```http
GET /figurinhas/1/imagem
```

## Exemplo de uso

Abra no navegador:

```text
http://localhost:8000/figurinhas
```

Ou acesse diretamente uma imagem:

```text
http://localhost:8000/figurinhas/10/imagem
```

## Testes

Para executar os testes:

```cmd
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Observações

As figurinhas são detectadas automaticamente a partir dos arquivos presentes na pasta `figurinhas`, então basta adicionar novas imagens para que elas passem a ser disponibilizadas pela API.
