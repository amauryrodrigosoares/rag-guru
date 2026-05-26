import os
from dotenv import load_dotenv
from llama_index.core import SimpleDirectoryReader, StorageContext, VectorStoreIndex
from llama_index.core.node_parser import CodeSplitter
from llama_index.vector_stores.pinecone import PineconeVectorStore
from llama_index.embeddings.google import GooglePaLMEmbedding # Ou Gemini conforme versão
from pinecone import Pinecone

# Carregar variáveis de ambiente
load_dotenv()

def run_ingestion():
    print("🚀 Iniciando processo de ingestão...")
    
    # 1. Configuração do Pinecone
    pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
    pinecone_index = pc.Index(host=os.getenv("PINECONE_HOST"))
    
    vector_store = PineconeVectorStore(pinecone_index=pinecone_index)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    # 2. Configuração do Modelo de Embedding (Google Gemini)
    # Nota: Usando a classe mais recente para embeddings do Google
    from llama_index.embeddings.google import GoogleUniverseEmbedding
    embed_model = GoogleUniverseEmbedding(
        model_name="models/embedding-001",
        api_key=os.getenv("GOOGLE_API_KEY")
    )

    # 3. Leitura do Código Fonte
    # Ignoramos pastas de ambiente e configuração
    def is_code_file(file_path):
        extensions = ['.py', '.js', '.ts', '.html', '.css']
        return any(file_path.endswith(ext) for ext in extensions)

    reader = SimpleDirectoryReader(
        input_dir=".",
        recursive=True,
        required_exts=['.py', '.js', '.ts'],
        exclude=["node_modules", ".venv", ".git", "backend", "frontend", "ingestion"]
    )
    
    documents = reader.load_data()
    print(f"📄 {len(documents)} arquivos carregados.")

    # 4. Particionamento Inteligente (CodeSplitter)
    # Focado em Python para esta PoC inicial
    splitter = CodeSplitter(
        language="python",
        chunk_lines=40,
        chunk_lines_overlap=15,
        max_chars=1500
    )
    
    nodes = splitter.get_nodes_from_documents(documents)
    print(f"🧩 Código quebrado em {len(nodes)} blocos lógicos.")

    # 5. Upsert para o Pinecone
    # Para a PoC, limpamos o índice e reindexamos tudo
    print("🧹 Limpando índice existente para reindexação total...")
    pinecone_index.delete(delete_all=True)
    
    print("📡 Enviando vetores para o Pinecone...")
    index = VectorStoreIndex(
        nodes, 
        storage_context=storage_context, 
        embed_model=embed_model
    )
    
    print("✅ Ingestão concluída com sucesso!")

if __name__ == "__main__":
    run_ingestion()
