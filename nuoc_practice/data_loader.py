import wikipedia

def load_wikipedia_docs(n=1000):
    docs = []
    titles = wikipedia.random(n)

    if isinstance(titles, str):
        titles = [titles]

    for title in titles:
        try:
            page = wikipedia.page(title, auto_suggest=False)
            docs.append(page.content)
        except:
            pass

    return docs
