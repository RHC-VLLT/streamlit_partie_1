import streamlit as st
import pandas as pd

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/taxis.csv"
df = pd.read_csv(url)

pb_list = list(df['pickup_borough'].dropna().unique())
pb_list.append("Gotham")

st.write("___")
st.title("Good Morning Vietnam")
st.write("___")
# Titre de section important (taille 1)
choix = st.selectbox("Indiquez votre arrondissement de récupération", pb_list)

# Affiche une ligne de texte simple (sans mise en forme particulière)
st.text(f"Tu as choissis : {choix}")

if choix == 'Manhattan':
    st.image("https://images.unsplash.com/photo-1541336032412-2048a678540d?q=80&w=987&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D")
elif choix ==  'Queens':
    st.image("https://images.unsplash.com/photo-1550860759-22105316bc44?q=80&w=1035&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D")
elif choix == 'Brooklyn':
    st.image("https://fr.web.img6.acsta.net/pictures/21/07/15/12/30/1267132.jpg")
elif choix == 'Bronx':
    st.image("https://images.unsplash.com/photo-1689783101576-627f2fbdb8d5?q=80&w=987&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D")
elif choix == 'Gotham':
    st.image("https://images.unsplash.com/photo-1588860939994-ce4f7a537f03?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8MTF8fGJhdG1hbnxlbnwwfHwwfHx8MA%3D%3D")
