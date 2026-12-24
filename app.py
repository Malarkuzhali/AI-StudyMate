import streamlit as st
import fitz

st.title("AI StudyMate")
st.subheader("Upload Your Study PDF")

uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if uploaded_file is not None:
    st.success("PDF uploaded successfully!")

    pdf_bytes = uploaded_file.read()
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")

    st.write("Total Pages:", len(doc))

    for page_number, page in enumerate(doc, start=1):
        text = page.get_text()

        st.write(f"Page {page_number}")
        st.write(text)