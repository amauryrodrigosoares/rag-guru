---
name: streamlit-frontend-builder
description: Especialista em Frontend Streamlit para IA. Use para criar interfaces de chat, visualização de código e gestão de histórico de conversação.
---

# Streamlit Frontend Builder

## Overview
Esta habilidade foca na criação de uma interface de usuário rápida e intuitiva para interagir com o "Guru de Sistemas", utilizando Streamlit para renderização rica de Markdown e código.

## Componentes da Interface

### 1. Layout de Chat
- Uso de `st.chat_message` e `st.chat_input`.
- Mantimento do histórico na `st.session_state`.

### 2. Renderização de Código
- Suporte nativo a Markdown com destaque de sintaxe.
- Botões de "copiar código" automáticos.

### 3. Integração com Backend
- Comunicação via `requests` ou `httpx` com a API FastAPI.
- Tratamento de estados de carregamento (spinners).

### 4. Visualização de Fontes
- Expansores (`st.expander`) para mostrar quais arquivos de código foram consultados pela IA.

## Recursos Bundled

### references/
- `streamlit_app.py`: Template completo da interface de chat.
- `style_utils.py`: Funções para customização visual (CSS in Streamlit).
