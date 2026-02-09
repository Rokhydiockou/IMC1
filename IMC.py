import streamlit as st

#st.title est employé pour écrire le titre de l'application
st.title ("IMC")

#st.number_input est utilisé pour entrer une valeur de type nombre

poids= st.number_input("Veuillez saisir le poids du patient:")
taille= st.number_input("Veuillez la taille du patient:")

#calcul à faire

if st.button("CALCUL"):

    imc=poids/(taille**2)

    st.write(imc)

    if imc < 18.5:

        st.warning("Maigre")
        
    elif 18.5<imc<25:

        st. success("Poids normal")

    elif 25<imc<30:

        st.warning("Obése")

    else:
        st.info("ceci n'est pas un nombre")

        