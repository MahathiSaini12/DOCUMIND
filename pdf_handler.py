import streamlit as st
from pypdf import PdfReader

def extracted_text(pdf):
 if pdf is not None:
    try:
        new_pdf = PdfReader(pdf)
        pages = new_pdf.pages
        all_extracted_text = ""
        for page in pages:
            pdf_text = page.extract_text() or ""
            all_extracted_text+=pdf_text 
    except Exception as e:
        print(f"Error while reading PDF: {e}")
 #for user content or message they are sending will be the all_extracted_text
    return all_extracted_text
 else:
  return ""

