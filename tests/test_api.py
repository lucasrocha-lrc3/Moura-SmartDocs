from fastapi.testclient import TestClient

import app.main as main_module
from app.main import app

client = TestClient(app)

def test_root_endpoint() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Bem-vindo ao Moura Smart Docs API"

def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_perguntar_endpoint(monkeypatch) -> None:
    # A função falsa precisa retornar as chaves corretas agora
    def fake_ask_question(question: str, top_k: int = 3):
        assert question == "Qual é o objetivo do projeto?"
        assert top_k == 2
        return {"resposta": "Resposta gerada localmente", "fontes": ["documento_1.md"]}

    monkeypatch.setattr(main_module, "ask_question", fake_ask_question)

    # Chamando a rota correta com o payload correto
    response = client.post(
        "/perguntar",
        json={"pergunta": "Qual é o objetivo do projeto?", "top_k": 2},
    )

    assert response.status_code == 200
    assert response.json()["resposta"] == "Resposta gerada localmente"
    assert response.json()["fontes"] == ["documento_1.md"]

def test_perguntar_endpoint_erro_validacao() -> None:
    # Testa se a API bloqueia o envio de uma string vazia (caso de borda)
    response = client.post(
        "/perguntar",
        json={"pergunta": ""},
    )
    
    # O FastAPI deve retornar 422 Unprocessable Entity
    assert response.status_code == 422