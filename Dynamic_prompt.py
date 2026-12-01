from langchain_huggingface import ChatHuggingFace , HuggingFacePipeline
import streamlit as st
from langchain_core.prompts import PromptTemplate , load_prompt

import os
os.environ['HF_HOME'] = 'D:/hugging_face_cache'

llm = HuggingFacePipeline.from_model_id(
    model_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0" ,
    task = 
)