import streamlit as st
import Funciones as fs
st.title("Aplicación de funciones")
capital = st.number_input("Ingrese el capital",100,10000,3000) #Min y Max value
tiempo = st.number_input("Ingrese el tiempo")
tasa_interes = st.number_input("Ingrese la tasa de interés")
interes = fs.interes_simple(capital_inicial=capital,
                            tiempo_meses=tiempo,
                            tasa_interes=tasa_interes)
st.write("El interés simple es:",int(interes))
