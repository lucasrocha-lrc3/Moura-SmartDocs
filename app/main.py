from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, HTTPException
from app.rag_service import ask_question
from app.schemas import HealthResponse, QueryRequest, QueryResponse
from app.database import init_db, salvar_historico

# Inicializa a tabela no SQLite assim que a API carrega
init_db()

app = FastAPI(
    title="Moura Smart Docs",
    description="API para consulta de documentos usando um fluxo simples de RAG.",
    version="1.0.0",
)

@app.get("/", summary="Mensagem inicial")
def read_root() -> dict[str, str]:
    return {"message": "Bem-vindo ao Moura Smart Docs API"}

@app.get("/health", response_model=HealthResponse, summary="Verifica saúde da API")
def health_check() -> HealthResponse:
    return HealthResponse(status="ok")

@app.post("/perguntar", response_model=QueryResponse, summary="Pergunta ao sistema de busca e resposta")
def ask_question_endpoint(payload: QueryRequest) -> QueryResponse:
    try:
        result = ask_question(payload.pergunta, top_k=payload.top_k)
        resposta = result["resposta"]
        fontes = result.get("fontes", [])

        # Salva o registro da pergunta no banco de dados SQLite
        salvar_historico(payload.pergunta, resposta, fontes)

        return QueryResponse(resposta=resposta, fontes=fontes)
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao processar sua pergunta: {str(exc)}",
        ) from exc

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)