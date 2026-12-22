import streamlit as st
from pathlib import Path

ORDNER = Path("Dateien")

st.title("📚 Projektunterlagen")

pdfs = sorted(ORDNER.glob("*.pdf"))

if not pdfs:
    st.info("Keine PDF-Dateien gefunden.")
else:
    for pdf in pdfs:
        st.header(pdf.stem)

        pdf_bytes = pdf.read_bytes()

        # PDF direkt anzeigen
        st.pdf(pdf_bytes)

        # Download anbieten
        st.download_button(
            "📥 PDF herunterladen",
            data=pdf_bytes,
            file_name=pdf.name,
            mime="application/pdf",
            key=f"download_{pdf.name}"
        )

        st.divider()