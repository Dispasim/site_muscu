import streamlit as st

def home():
    st.title("Accueil")

def stats():
    st.title("Stats")

pg = st.navigation([
    st.Page(home),
    st.Page(stats)
])

pg.run()
