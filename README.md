# Moura Smart Docs (MVP)

Este projeto fornece uma API REST em FastAPI projetada para funcionar como um Assistente Inteligente Corporativo. A aplicação recebe uma pergunta em linguagem natural, procura a resposta dentro de um conjunto de documentos locais, responde de forma clara utilizando um modelo de IA generativa e persiste o histórico de consultas em um banco de dados SQLite.

A arquitetura usa o padrão RAG (Retrieval-Augmented Generation), onde o sistema recupera trechos relevantes dos arquivos corporativos armazenados em `data/` e os utiliza como contexto para o LLM gerar uma resposta precisa e sem alucinações.

## Tecnologias Utilizadas
- **Python 3.11+**
- **FastAPI** (Web framework assíncrono e de alto desempenho)
- **Pydantic** (Validação de dados e schemas)
- **Google Gemini** (IA Generativa)
- **SQLite3** (Persistência leve de dados e histórico)

## Estrutura do Projeto

```text
moura-smart-docs/
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   ├── rag_service.py
│   └── schemas.py
├── data/
│   ├── faq_beneficios.md
│   ├── politica_ferias.md
│   ├── seguranca_informacao.md
│   └── trabalho_remoto.md
├── tests/
│   └── test_api.py
├── .env.example
├── .gitignore
├── DECISOES.md
├── historico.db
├── README.md
└── requirements.txt

python -m venv .venv
source .venv/bin/activate

python -m venv .venv
Set-ExecutionPolicy Unrestricted -Scope CurrentUser
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt

cp .env.example .env

Copy-Item .env.example .env