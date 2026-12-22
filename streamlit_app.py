import streamlit as st
from pathlib import Path

ORDNER = Path(__file__).parent / "Dateien"

st.title("📚 Projektunterlagen")

pdfs = sorted(ORDNER.rglob("*.pdf"))

for pdf in pdfs:
    st.subheader(pdf.stem)

    pdf_bytes = pdf.read_bytes()

    st.download_button(
        "📥 PDF herunterladen",
        data=pdf_bytes,
        file_name=pdf.name,
        mime="application/pdf",
        key=str(pdf)
    )