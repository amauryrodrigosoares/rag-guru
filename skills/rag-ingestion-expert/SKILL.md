---
name: rag-ingestion-expert
description: Especialista em ingestão de código para sistemas RAG. Use para configurar o LlamaIndex (CodeSplitter), Pinecone e automação via GitHub Actions.
---

# Rag Ingestion Expert

## Overview
Esta habilidade fornece workflows para a ingestão automatizada de repositórios de código em bancos de dados vetoriais, otimizando a recuperação semântica para LLMs focados em engenharia de software.

## Workflow de Ingestão

### 1. Preparação do Ambiente
- Instalar dependências: `llama-index`, `pinecone-client`, `llama-index-vector-stores-pinecone`, `llama-index-embeddings-google`.
- Configurar variáveis: `PINECONE_API_KEY`, `PINECONE_ENVIRONMENT`, `PINECONE_INDEX_NAME`, `GOOGLE_API_KEY`.

### 2. Particionamento de Código (Chunking)
- Utilize o `CodeSplitter` do LlamaIndex para respeitar a estrutura sintática (funções, classes).
- Suporte a linguagens: Python, TypeScript, JavaScript.
- Configuração ideal:
  - `chunk_lines`: 40
  - `chunk_lines_overlap`: 15
  - `max_chars`: 1500

### 3. Indexação no Pinecone
- Modelo de Embedding sugerido: `models/embedding-001` (Google Gemini).
- Metadados essenciais: `file_path`, `file_name`, `language`, `start_line`.

### 4. Automação GitHub Actions
- Configurar segredos no repositório GitHub.
- Criar workflow que executa apenas em mudanças nos arquivos de código (ignorar docs, markdown).

## Recursos Bundled

### references/
- `ingestion_template.py`: Script base para ingestão.
- `github_action_template.yml`: Template para o workflow do GitHub.
