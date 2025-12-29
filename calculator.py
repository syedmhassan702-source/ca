import streamlit as st 

st.title("calculator")
num_1 = st.number_input("enter first number: ")
num_2 = st.number_input("enter secound number: ")
operator = st.text_input("select your operator",["+","-","*","/"])

if operator == "+":
    st.success(num_1+num_2 )
elif operator == "-":
    st.success(num_1-num_2 )
elif operator == "*":
    st.success(num_1*num_2 )
elif operator == "/":
    st.success(num_1/num_2 )
else:
    st.error("Syntax error")           