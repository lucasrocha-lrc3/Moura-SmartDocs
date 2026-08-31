from pydantic import BaseModel, Field

class QueryRequest(BaseModel):
    pergunta: str = Field(..., min_length=1, description="Pergunta feita pelo usuário")
    top_k: int = Field(default=3, ge=1, le=10, description="Número de trechos relevantes a recuperar")

class QueryResponse(BaseModel):
    resposta: str
    fontes: list[str] = []

class HealthResponse(BaseModel):
    status: str = "ok"