from flask import Flask, request, jsonify, render_template_string
from tfidf_store import TfidfStore
from llm import generate_answer

app = Flask(__name__)

store = TfidfStore.load()

@app.route("/", methods=["GET"])
def home():
    return render_template_string("""
    <h2>Wikipedia Chatbot</h2>
    <input id="q" size="60" placeholder="Ask a question..." />
    <button onclick="ask()">Ask</button>
    <pre id="out"></pre>

    <script>
    async function ask() {
      const q = document.getElementById("q").value;
      const res = await fetch("/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({question: q})
      });
      const data = await res.json();
      document.getElementById("out").innerText = data.answer;
    }
    </script>
    """)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    question = data["question"]

    docs = store.query(question, k=3)
    context = "\n\n".join(docs[:2])

    answer = generate_answer(context, question)
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)
