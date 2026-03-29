from langchain_community.document_loaders import PyPDFLoader
#from pi_heif import register_heif_openerpy



# def load_pdf(file_path):
#     loader = PyPDFLoader(file_path)
#     documents = loader.load()

#     # combine all pages
#     text = "\n".join([doc.page_content for doc in documents])
    
#     return text

from unstructured.partition.pdf import partition_pdf

def extract_layout(file_path):
    elements = partition_pdf(file_path)

    return elements




def build_text(elements):
    text_blocks = []

    for el in elements:
        if hasattr(el, "text") and el.text:
            text_blocks.append(el.text.strip())

    return "\n".join(text_blocks)



import re

def is_heading(line):
    line = line.strip()

    # Rule 1: Ends with colon (strong signal)
    if line.endswith(":") and len(line) < 100:
        return True

    # Rule 2: Title-like (capitalized words)
    if line.istitle() and len(line) < 80:
        return True

    # Rule 3: Contains keywords (optional upgrade)
    keywords = ["command", "introduction", "summary"]
    if any(k in line.lower() for k in keywords) and len(line) < 100:
        return True

    return False


def parse_paragraphs(text):
    lines = text.split("\n")

    paragraphs = []
    current = ""

    for line in lines:
        line = line.strip()

        if not line:
            continue

        # 🚨 HEADING DETECTED
        if is_heading(line):
            if current:
                paragraphs.append(current.strip())
            current = line

        else:
            current += " " + line

    if current:
        paragraphs.append(current.strip())

    return paragraphs


import re
import unicodedata

def clean_text(text: str) -> str:
    # normalize unicode
    text = unicodedata.normalize("NFKC", text)

    # fix hyphenation
    text = re.sub(r'-\n', '', text)

    # remove extra spaces (BUT KEEP NEWLINES)
    text = re.sub(r'[ \t]+', ' ', text)

    # remove too many newlines
    text = re.sub(r'\n{2,}', '\n\n', text)

    return text.strip()