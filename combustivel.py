import streamlit as st
st.title('calculadora de combustível')
st.subheader('escolha entre gasolina ou etanol')
gasolina = st.number_input('digite o valor da gasolina', min_value = 0.0)
etanol = st.number_input('digite o valor do etanol', min_value = 0.0)
if gasolina >0:
    resultado = etanol/gasolina
    if resultado <0.7:
        msg = 'abasteça com gasolina'
    else:
        msg = 'abasteça com gasolina'
else:
    st.warning('o valor da gasolina não pode ser igual a zero')

if st.button('calcular'):
    st.info(msg)
    st.balloons()

