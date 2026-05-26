---
name: fastapi-rag-engine
description: Especialista em Backend FastAPI para sistemas RAG. Use para implementar rotas de busca semântica, integração com Gemini Pro e lógica de recuperação de contexto.
---

# FastAPI RAG Engine

## Overview
Esta habilidade orienta a construção de uma API robusta que serve como ponte entre a interface do usuário e o banco de dados vetorial, utilizando o Google Gemini para raciocínio técnico.

## Core Capabilities

### 1. Arquitetura da API
- Framework: `FastAPI`.
- Servidor: `Uvicorn`.
- Endpoints principais: `/ask` (POST) e `/health` (GET).

### 2. Motor de Recuperação (Retrieval)
- Conversão da pergunta do usuário em vetor.
- Busca por similaridade no Pinecone.
- Filtragem por metadados (ex: priorizar arquivos em `src/`).

### 3. Geração de Resposta (Augmentation)
- System Prompt do "Guru": Deve atuar como um Tech Lead Sênior, ser direto e fornecer exemplos de código baseados no contexto recuperado.
- Janela de Contexto: Aproveitar a grande janela do Gemini para incluir múltiplos trechos de código.

### 4. Streaming e Performance
- Implementação de `StreamingResponse` para respostas em tempo real.
- Cache de embeddings frequentes.

## Recursos Bundled

### references/
- `fastapi_app.py`: Estrutura básica da API.
- `prompts.md`: Coleção de system prompts otimizados para diferentes tipos de consultas técnicas.
