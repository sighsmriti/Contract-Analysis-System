import streamlit as st

from utils.file_reader import read_file
from models.ner import extract_entities
from models.summarizer import generate_summary
from models.clause_detector import detect_clauses


st.title("AI Contract Analyzer")

st.write("Upload a contract to extract key information.")


uploaded_file = st.file_uploader("Upload Contract", type=["pdf", "txt"])


if uploaded_file:

    text = read_file(uploaded_file)

    st.subheader("Extracted Text")
    st.write(text[:1000])

    st.subheader("Named Entities")

    entities = extract_entities(text)

    for ent in entities:
        st.write(ent)


    st.subheader("Contract Summary")

    summary = generate_summary(text)
    st.write(summary)


    st.subheader("Detected Clauses")

    clauses = detect_clauses(text)

    if clauses:
        for clause in clauses:
            st.write(clause)
    else:
        st.write("No clauses detected.")
