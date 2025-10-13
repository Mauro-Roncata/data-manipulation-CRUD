# Sistema de Gerenciamento de Usuários (CRUD em Python)

![Python](https://img.shields.io/badge/Python-3.7%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 📝 Descrição

Este projeto é um sistema simples de **CRUD (Create, Read, Update, Delete)** desenvolvido em Python para gerenciar registros de usuários. Todas as informações são armazenadas e manipuladas em um arquivo de texto no formato **CSV**.

O programa é executado via terminal e apresenta um menu interativo para que o usuário possa realizar as operações básicas de cadastro:

-   Adicionar novos usuários.
-   Listar todos os usuários cadastrados.
-   Editar as informações de um usuário existente.
-   Excluir um usuário.
-   Buscar usuários por nome.

## ✨ Funcionalidades

-   **Criar (Create)**: Adiciona um novo usuário ao arquivo `dados.csv`, gerando um ID único e sequencial.
-   **Ler (Read)**: Exibe uma lista formatada de todos os usuários cadastrados e permite a busca por nome.
-   **Atualizar (Update)**: Permite editar o nome e o e-mail de um usuário existente, localizando-o pelo CPF.
-   **Deletar (Delete)**: Remove o registro de um usuário do arquivo, também o localizando pelo CPF.
-   **Estrutura Modular**: O código é organizado em módulos, separando cada operação CRUD em seu próprio arquivo para facilitar a manutenção e leitura.

## 📂 Estrutura do Projeto

O projeto está organizado da seguinte forma para garantir um código limpo e de fácil manutenção:

```
DATA-MANIPULATION-CRUD/
│
├── datacsv/
│   └── dados.csv           # Arquivo que armazena os dados dos usuários
│
├── operations/
│   ├── create.py           # Módulo para adicionar usuários
│   ├── read.py             # Módulo para listar os usuários
│   ├── update.py           # Módulo para editar usuários
│   ├── delete.py           # Módulo para excluir usuários
│   └── search.py           # Módulo para buscar usuários
│
├── main.py                 # Arquivo principal que executa o menu
└── README.md               # Este arquivo
```

## 🛠️ Tecnologias Utilizadas

-   **Python 3**: Linguagem principal do projeto.
-   **Módulo `csv`**: Biblioteca nativa do Python para manipulação de arquivos CSV.


## 👨‍💻 Autor

-   **Mauro Roncata**
-   **GitHub:** [@Mauro-Roncata](https://github.com/Mauro-Roncata)
