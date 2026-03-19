from setuptools import setup, find_packages

setup(
    name="youtube-summarizer-qa",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "youtube-transcript-api==1.2.1",
        "faiss-cpu==1.8.0",
        "langchain==0.2.6",
        "langchain-community==0.2.6",
        "ibm-watsonx-ai==1.0.10",
        "langchain_ibm==0.1.8",
        "huggingface_hub==0.19.3",
        "gradio==4.44.1",
        "streamlit==1.40.0",
    ],
)