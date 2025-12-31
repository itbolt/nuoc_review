from sklearn.feature_extraction.text import TfidfVectorizer
import pickle


class TfidfStore:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        self.documents = []
        self.document_vectors = None


    def build(self, documents):
        self.documents = documents
        # Convert documents into TF-IDF vectors
        self.document_vectors = self.vectorizer.fit_transform(documents)


    def query(self, query, k=3):
        #convert the query into a TF-IDF vector
        query_vector = self.vectorizer.transform([query])

        #compute similarity scores using dot product
        similarity_scores = (self.document_vectors @ query_vector.T).toarray()

        #convert to a simple list
        similarity_scores = similarity_scores.flatten()

        #get indices of best-matching documents
        best_indices = similarity_scores.argsort()[-k:][::-1]

        #return the actual document texts
        return [self.documents[i] for i in best_indices]


    def save(self, filename="tfidf_store.pkl"): #saving database to disk
        with open(filename, "wb") as f:
            pickle.dump(self, f)


    @staticmethod
    def load(filename="tfidf_store.pkl"): #loading database from disk
        with open(filename, "rb") as f:
            return pickle.load(f)
