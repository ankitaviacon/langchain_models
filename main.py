from langchain_openai import ChatOpenAi
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

st.head('Research Tool')

st.text_input=st.text_input("Enter your prompt")

if st.button("Summarize"):
    result=model.invoke(user_input)
    st.write(result.content)