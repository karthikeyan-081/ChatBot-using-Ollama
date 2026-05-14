import streamlit as st
import requests
import json


def ollama_response(prompt : str, model : str):
    try:
        url = "http://localhost:11434/api/generate"
        headers = {"Content-Type": "application/json"}
        data = {
            "model":model,
            "prompt":prompt,
            "stream":False
        }
        
        input = json.dumps(data)
        response = requests.post(
            url,
            json=data
        )
        response.raise_for_status()
        result = response.json()
        
        return result.get("response","No response")
    
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching models: {e}")
        return 
        
def get_models():
    try:
        response = requests.get( "http://localhost:11434/api/tags")
        data = response.json()
        models = [
            model["name"]
            for model in data.get("models",[])
        ]
        
        return models
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching models: {e}")
        return []
    
    
#Streamlit app


if "messages" not in st.session_state:
    st.session_state.messages=[]
    
st.title("Ollama Chat Bot")
with st.sidebar:
    models = ["select a model"]+get_models()
    selected  = st.selectbox(
        "select a model",
        models
    )
 
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
            
if prompt := st.chat_input("Ask a any question..."):
    with st.chat_message("User"):
        st.markdown(prompt)
        st.session_state.messages.append(
    {
        "role":"user",
        "content":prompt
    }
        )
    with st.chat_message("assistant"):
        res = ollama_response(prompt,selected)
        st.markdown(res)
         
        st.session_state.messages.append(
    {
        "role":"assistant",
        "content":prompt
    }
)
            