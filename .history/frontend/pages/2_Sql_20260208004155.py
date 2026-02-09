import streamlit as st
import requests

def sql_request(query):
    url = 'http://127.0.0.1:8000/api/sql/'

    data = {
        'query': query
    }
    response = requests.post(url, json=data)

        # Vérification du résultat
    if response.status_code == 200:

        return response.json()  # si la réponse est en JSON
    else:
        return response.text

st.set_page_config(
    page_title="Sql",
    page_icon="👋",
)

st.title("test")
st.write("Hello Streamlit 👋")

query = st.text_area("Écris quelque chose :")

response = ''
if st.button("Envoyer"):
    response = sql_request(query)


st.write(response)