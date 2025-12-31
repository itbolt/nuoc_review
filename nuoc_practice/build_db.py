from data_loader import load_wikipedia_docs
from tfidf_store import TfidfStore

docs = load_wikipedia_docs(1000)

store = TfidfStore()
store.build(docs)
store.save()

print("✅ TF-IDF database built with", len(docs), "documents")
