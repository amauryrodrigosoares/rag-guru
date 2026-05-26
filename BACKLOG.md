# Backlog do Projeto: Guru de Sistemas (PoC RAG)

Este documento rastreia o progresso do desenvolvimento da Prova de Conceito do assistente de IA.

## 🔄 Épico 1: Setup do Projeto Local
- [x] **Task 1.1: Estrutura de Pastas e Ambientes**
  - [x] Criar `/backend` e `/ingestion`.
  - [x] Configurar ambiente virtual Python.
  - [x] Instalar dependências (fastapi, uvicorn, llama-index, pinecone-client).
- [x] **Task 1.2: Configuração do Banco Vetorial (Pinecone)**
  - [x] Criar índice no Pinecone.
  - [x] Gerar API Key.

## 🔄 Épico 2: A Esteira de Ingestão (Via GitHub Actions)
- [x] **Task 2.1: O Script de Processamento (Python)**
  - [x] Criar `ingestion/update_rag.py`.
  - [x] Implementar leitura de arquivos e `CodeSplitter`.
- [x] **Task 2.2: Geração e Upsert de Embeddings**
  - [x] Configurar modelo de embeddings.
  - [x] Implementar lógica de upsert (limpeza e reindexação total para PoC).
- [ ] **Task 2.3: Configuração da GitHub Action**
  - [ ] Criar `.github/workflows/rag_update.yml`.
  - [ ] Configurar segredos (API Keys) no GitHub.

## 🧠 Épico 3: Backend da Conversa (A API RAG)
- [ ] **Task 3.1: Endpoint de Consulta**
  - [ ] Criar servidor FastAPI em `/backend`.
  - [ ] Implementar rota `POST /ask`.
- [ ] **Task 3.2: Busca e Geração**
  - [ ] Implementar conversão de query para embedding.
  - [ ] Realizar busca semântica no Pinecone.
- [ ] **Task 3.3: Engenharia de Prompt e Retorno**
  - [ ] Definir System Prompt do Tech Lead.
  - [ ] Retornar resposta com referências de arquivos.

## 🖥️ Épico 4: Interface de Chat (Frontend da PoC)
- [ ] **Task 4.1: Tela de Interação Simples**
  - [ ] Criar interface Streamlit.
  - [ ] Implementar histórico de mensagens.
- [ ] **Task 4.2: Formatação de Código**
  - [ ] Configurar renderização de Markdown e syntax highlighting.
