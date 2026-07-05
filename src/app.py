"""
Module: 
    app.py

Description:
    Provides browser-based chat interface for AskTeena
    Accepts natural language questions and displays answers

Author:
    Gayatri Anne

Created:
    05-Jul-2026

Usage:
    Run directly to start the AskTeena web server
    Open browser at http://127.0.0.1:5000 to access the chat interface
   
"""

from flask import Flask, request, jsonify, render_template_string
from query import ask

# create the Flask app instance
app = Flask(__name__)

#HTML for the chat interface
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AskTeena</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 50px auto; padding: 20px; }
        h1 { color: #2c3e50; }
        #chat-box { border: 1px solid #ccc; height: 400px; overflow-y: auto; padding: 15px; margin-bottom: 10px; border-radius: 8px; }
        .user-msg { background: #3498db; color: white; padding: 8px 12px; border-radius: 8px; margin: 5px 0; text-align: right; }
        .bot-msg { background: #f0f0f0; color: #333; padding: 8px 12px; border-radius: 8px; margin: 5px 0; }
        #question { width: 80%; padding: 10px; border-radius: 8px; border: 1px solid #ccc; }
        #send-btn { padding: 10px 20px; background: #2c3e50; color: white; border: none; border-radius: 8px; cursor: pointer; }
    </style>
</head>
<body>
    <h1>🤖 AskTeena — CRM Assistant</h1>
    <div id="chat-box"></div>
    <input type="text" id="question" placeholder="Ask me about your CRM data..." />
    <button id="send-btn" onclick="sendQuestion()">Ask</button>
    <script>
        function sendQuestion() {
            const question = document.getElementById('question').value;
            if (!question) return;
            const chatBox = document.getElementById('chat-box');
            chatBox.innerHTML += `<div class="user-msg">${question}</div>`;
            fetch('/ask', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({question: question})
            })
            .then(res => res.json())
            .then(data => {
                chatBox.innerHTML += `<div class="bot-msg">${data.answer}</div>`;
                chatBox.scrollTop = chatBox.scrollHeight;
            });
            document.getElementById('question').value = '';
        }
    </script>
</body>
</html>
"""

#Route 1 — serves the chat page when browser visits the home URL /
@app.route("/")
def home():
    return render_template_string(HTML)

# Route 2 — receives question, calls RAG pipeline, returns answer
@app.route("/ask", methods=["POST"])
def ask_question():
    #read JSON data sent from browser
    data = request.get_json()
    question = data["question"]

    #call RAGPipeline
    answer = ask(question)

    #send answer back to browser as JSON
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)





