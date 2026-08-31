# Decisões Técnicas

## 1) Uso de FastAPI

Escolhemos o FastAPI porque ele oferece alta produtividade para construir APIs REST em Python com validação automática via Pydantic, documentação interativa em Swagger e baixo custo de manutenção. Esse conjunto é ideal para protótipos e sistemas de IA com entrada estruturada.

## 2) Separação em módulos

A divisão em `app/main.py`, `app/schemas.py` e `app/rag_service.py` deixa o projeto mais legível e escalável. A camada de API fica isolada das regras de recuperação e geração de resposta, o que facilita testes e evoluções futuras.

## 3) RAG simples sem banco vetorial

Para manter a solução leve e executável em um ambiente local, a recuperação foi implementada com leitura direta dos arquivos em `data/` e comparação por sobreposição de palavras. Isso resolve bem projetos pequenos e médios sem exigir infraestrutura extra de vetores.

## 4) Fallback local

Quando a variável `OPENAI_API_KEY` não está presente, a API continua funcionando e responde com base no conteúdo recuperado dos documentos. Isso melhora a robustez e reduz a dependência de um provedor externo.

## 5) Validação de entrada com Pydantic

A estrutura `QueryRequest` garante que a pergunta exista e que `top_k` esteja em um intervalo válido. Isso evita erros silenciosos e deixa a API mais segura e previsível.

## 6) Documentos em Markdown e texto

O projeto aceita arquivos `.md` e `.txt` na pasta `data`, o que facilita o uso com material interno da empresa, notas de reunião, políticas e documentação técnica.

## 7) Testes automatizados básicos

A suíte de testes cobre os principais pontos de entrada da API. Isso ajuda a validar que a aplicação continua respondendo corretamente após alterações no código.
