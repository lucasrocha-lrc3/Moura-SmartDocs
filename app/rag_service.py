import os
import re
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = Path(os.getenv("DATA_DIR", str(BASE_DIR / "data")))


def _list_documents(data_dir: Path) -> list[Path]:
    if not data_dir.exists():
        return []
    return sorted(
        [
            path
            for path in data_dir.iterdir()
            if path.is_file() and path.suffix.lower() in {".md", ".txt"}
        ],
        key=lambda item: item.name.lower(),
    )


def _normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _load_chunks() -> list[dict[str, str]]:
    chunks: list[dict[str, str]] = []
    for document in _list_documents(DATA_DIR):
        text = document.read_text(encoding="utf-8")
        paragraphs = [part.strip() for part in re.split(r"\n\s*\n", text) if part.strip()]

        for index, paragraph in enumerate(paragraphs):
            chunks.append(
                {
                    "title": document.name,
                    "content": _normalize_text(paragraph),
                    "chunk_id": f"{document.name}#{index}",
                }
            )

    return chunks


def _score_chunk(question: str, chunk: dict[str, str]) -> float:
    question_tokens = set(re.findall(r"\w+", question.lower()))
    content_tokens = set(re.findall(r"\w+", chunk["content"].lower()))
    if not question_tokens:
        return 0.0
    overlap = question_tokens & content_tokens
    return len(overlap) / len(question_tokens)


def _retrieve_relevant_chunks(question: str, top_k: int = 3) -> list[dict[str, str]]:
    chunks = _load_chunks()
    ranked = sorted(
        chunks,
        key=lambda chunk: _score_chunk(question, chunk),
        reverse=True,
    )
    return ranked[:top_k]


def ask_question(question: str, top_k: int = 3) -> dict[str, Any]:
    relevant_chunks = _retrieve_relevant_chunks(question, top_k=top_k)

    # Chaves corrigidas para 'resposta' e 'fontes' (Requisito 3.2)
    if not relevant_chunks:
        return {
            "resposta": "Não encontrei documentos relevantes para responder sua pergunta no diretório de dados.",
            "fontes": [],
        }

    context = "\n\n".join(
        f"Fonte: {chunk['title']}\n{chunk['content']}"
        for chunk in relevant_chunks
    )

    fallback_answer = "Não encontrei essa informação nos documentos disponíveis."

    # A chave agora será a do Gemini (gerada no Google AI Studio)
    api_key = os.getenv("GEMINI_API_KEY") 
    if not api_key:
        return {
            "resposta": "Erro de configuração: Chave de API não encontrada.",
            "fontes": [],
        }

    try:
        # Configuração mágica: Usamos a biblioteca OpenAI, mas apontamos para o Google Gemini
        client = OpenAI(
            api_key=api_key,
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/" # Endpoint oficial do Google
        )
        
        # gemini-3.6-flash é o modelo gratuito, rápido e super capaz
        model_name = os.getenv("IA_MODEL", "gemini-3.6-flash") 
        
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Você é um assistente corporativo rigoroso. "
                        "Responda à pergunta do usuário baseando-se EXCLUSIVAMENTE no contexto fornecido. "
                        "Se a resposta não estiver explicitamente contida no contexto, você DEVE responder exatamente: "
                        "'Não encontrei essa informação nos documentos disponíveis.' Não invente informações."
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        f"Pergunta: {question}\n\nContexto disponível:\n{context}"
                    ),
                },
            ],
            temperature=0.1, # Mantém a IA focada e menos "criativa" (ideal para leitura de documentos)
        )
        
        answer = response.choices[0].message.content or fallback_answer
        
        return {
            "resposta": answer,
            "fontes": list(set(chunk["title"] for chunk in relevant_chunks)), # set() para remover fontes duplicadas
        }
    except Exception as e:
        return {
            "resposta": f"Erro interno ao consultar a IA: {str(e)}",
            "fontes": [],
        }