import streamlit as st 
import datetime

st.title("MELOSO BAKERY")
st.header("Welcome to Meloso Bakery Management System")
st.subheader("Manage your bakery with ease!")

st.write("""
Meloso Bakery offers a comprehensive solution for managing your bakery operations. From inventory tracking to sales analysis, our system is designed to streamline your workflow and boost productivity.
""")
st.text("Enter your bakery name:")
st.markdown('**Contact us at:**')
st.caption("Here you can login as Employee or Admin to access more features.")

code= '''def greet(name):
    return "Hello, " + name + "!"'''
st.code(code, language='python')
st.latex(r'''
E = mc^2''')

st.divider()

st.text_area("Feedback", 'Enter your feedback here...')
st.number_input("Rate our services (1-10):", min_value=1, max_value=10, value=5)

st.date_input("Select your preferred delivery date:", datetime.date.today() )