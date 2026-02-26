import streamlit as st
import google.generativeai as genai
import os
import re
from database_utils import get_schema, execute_query
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def get_best_model():
    try:
        available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        priority = ['models/gemini-1.5-flash', 'models/gemini-pro', 'models/gemini-1.5-flash-001']
        for p in priority:
            if p in available_models:
                return genai.GenerativeModel(p)
        return genai.GenerativeModel(available_models[0]) if available_models else None
    except Exception as e:
        st.error(f"AI Connection Error: {e}")
        return None

model = get_best_model()

st.set_page_config(page_title="AI SQL Copilot", layout="wide")
st.title("🤖 AI SQL Copilot (Multi-DB)")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("⚙️ Settings")
    db_choice = st.selectbox(
        "Select Active Database", 
        ["DB1", "DB2", "DB3"], 
        format_func=lambda x: {"DB1": "Company Sales", "DB2": "Marketing", "DB3": "Inventory"}[x]
    )
    
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.subheader(f"📂 Schema: {db_choice}")
    current_schema = get_schema(db_choice)
    st.code(current_schema, language="text")

# Display History
for msg in st.session_state.messages:
    with st.chat_message("user"):
        st.markdown(msg["question"])
    with st.chat_message("assistant"):
        st.markdown(f"**DB:** `{msg['db']}`")
        st.code(msg["sql"], language="sql")
        if isinstance(msg["result"], str):
            st.success(msg["result"])
        else:
            st.dataframe(msg["result"], use_container_width=True)

# Input
user_input = st.chat_input(f"Ask about {db_choice}...")

if user_input:
    if model:
        with st.chat_message("user"):
            st.markdown(user_input)

        prompt = f"""
        You are a MySQL expert. Write SQL for: {user_input}
        SCHEMA: {current_schema}
        Rules: 
        1. Return ONLY raw SQL. 
        2. If you need to create a table AND insert data, separate the statements with a semicolon (;).
        """
        
        with st.spinner("Processing..."):
            try:
                response = model.generate_content(prompt)
                generated_sql = re.sub(r"```sql|```", "", response.text).strip()
                
                with st.chat_message("assistant"):
                    st.markdown(f"**DB:** `{db_choice}`")
                    st.code(generated_sql, language="sql")
                    
                    query_result = execute_query(db_choice, generated_sql)
                    
                    if isinstance(query_result, str):
                        st.success(query_result)
                    else:
                        st.dataframe(query_result, use_container_width=True)
                
                st.session_state.messages.append({
                    "question": user_input,
                    "db": db_choice,
                    "sql": generated_sql,
                    "result": query_result
                })
            except Exception as e:
                st.error(f"Error: {e}")