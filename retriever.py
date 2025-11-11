from utils import search_docs, add_docs as _add_docs

def query(text, k=5):
    return search_docs(text, k)

def add_docs(text_list):
    _add_docs(text_list)

