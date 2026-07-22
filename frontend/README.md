# 🏆 Álbum de Figurinhas - Brasil Pentacampeão

Um álbum de figurinhas digital e interativo dedicado a celebrar as cinco conquistas da Seleção Brasileira na Copa do Mundo (1958, 1962, 1970, 1994 e 2002). 

---

## 📋 Sobre o Projeto

Este projeto consiste em uma aplicação web interativa onde o usuário pode navegar por um álbum de figurinhas comemorativo da história do futebol brasileiro. O objetivo principal é resgatar momentos marcantes que fizeram parte das vitorias do Brasil na copa do mundo de futebol.

### 🚀 Funcionalidades
* **Navegação Interativa:** Experiência visual de folhear o álbum e visualizar figurinhas.
* **Seções por Ano:** Páginas dedicadas a cada um dos cinco títulos mundiais.
* **Design Temático:** Interface estilizada nas cores e na identidade da Seleção Brasileira.

---

## 🛠️ Tecnologias Utilizadas

* **HTML5:** Estruturação das páginas e seções do álbum.
* **CSS3:** Estilização, layout responsivo e efeitos visuais.
* **JavaScript:** Lógica de navegação, dinamismo na exibição de dados e interatividade.

---
Este projeto foi evoluído para uma versão completa com frontend e backend, com uma nova identidade visual, novas imagens, melhorias no README e ajustes no servidor backend.

## O que mudou

- Interface visual totalmente reformulada
- Novas imagens adicionadas ao álbum
- README atualizado com instruções mais claras
- Backend ajustado para servir as figurinhas para o frontend
- Estrutura reorganizada para funcionar a partir de uma única pasta principal: `album-de-figurinhas-copa`

## Estrutura do projeto

```text
album-de-figurinhas-copa/
├── backend/
│   ├── main.py
│   ├── figurinhas/
│   └── README.md
└── frontend/
    ├── index.html
    ├── style.css
    ├── app.js
    └── README.md
```

## Como executar o projeto completo

### 1. Entre na pasta principal do projeto

```cmd
cd c:\caminho\para\album-de-figurinhas-copa
```

### 2. Execute o backend

Entre na pasta `backend` e crie um ambiente virtual:

```cmd
cd backend
py -m venv .venv
.venv\Scripts\activate.bat
pip install fastapi uvicorn
```

Inicie o servidor:

```cmd
.venv\Scripts\python.exe main.py
```

O backend ficará disponível em:

```text
http://localhost:8000/figurinhas
```

### 3. Execute o frontend

Abra a pasta `frontend` no navegador ou use uma extensão como Live Server no VS Code.

Você pode abrir diretamente o arquivo:

```text
frontend/index.html
```

Ou, se preferir, inicie um servidor simples na pasta `frontend`.

## Como o projeto funciona

- O frontend exibe a interface do álbum.
- O backend fornece as figurinhas e as imagens por meio de uma API.
- O frontend consome essa API para montar a experiência completa do álbum.

## Observações

- O projeto agora funciona como uma aplicação completa com front-end e back-end.
- Todas as instruções foram atualizadas para execução a partir da pasta principal `album-de-figurinhas-copa`.

## Origem

Este projeto é uma adaptação e evolução do projeto original de álbum de figurinhas criado durante a Imersão Arquitetura Web com IA da Alura, agora com temática de Copas do Brasil.