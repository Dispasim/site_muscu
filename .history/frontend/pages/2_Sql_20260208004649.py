import streamlit as st
import requests
import json
import pandas as pd

def sql_request(query):
    url = 'http://127.0.0.1:8000/api/sql/'

    data = {
        'query': query
    }
    response = requests.post(url, json=data)

        # Vérification du résultat
    if response.status_code == 200:

        return True,response.json()  # si la réponse est en JSON
    else:
        return False,response.text

st.set_page_config(
    page_title="Sql",
    page_icon="👋",
)

st.title("test")
st.write("Hello Streamlit 👋")

query = st.text_area("Écris quelque chose :")

response = ''
succes = False
if st.button("Envoyer"):
    succes,response = sql_request(query)

if succes:

    df = pd.DataFrame(json.loads(response))

    st.write("Voici le tableau :")
    st.dataframe(df) 
else:
    st.write(response)