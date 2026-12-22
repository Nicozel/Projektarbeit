import streamlit as st
from pathlib import Path
import base64

ORDNER = Path("Dateien")

st.title("📚 Projektunterlagen")

pdfs = sorted(ORDNER.rglob("*.pdf"))

if not pdfs:
    st.info("Keine PDF-Dateien gefunden.")
else:
    for pdf in pdfs:
        st.header(pdf.stem)

        pdf_bytes = pdf.read_bytes()

        # PDF als Base64 für den Browser
        pdf_base64 = base64.b64encode(pdf_bytes).decode("utf-8")

        # PDF Viewer
        st.markdown(
            f"""
            <iframe
                src="data:application/pdf;base64,{pdf_base64}"
                width="100%"
                height="800"
                style="border: 1px solid #ccc; border-radius: 8px;"
            ></iframe>
            """,
            unsafe_allow_html=True
        )

        # Download
        st.download_button(
            "📥 PDF herunterladen",
            data=pdf_bytes,
            file_name=pdf.name,
            mime="application/pdf",
            key=f"download_{pdf}"
        )

        st.divider()