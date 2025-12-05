import sys
import os

parent = os.path.dirname(__file__)
mod = os.path.join(parent, "chatbot")
sys.path.append(mod)

from flask import Flask, render_template, request, session
from chatbot.generate_responses import generate_answer, speak
from collections import deque

# list of previous queries and answers
query_list = deque(maxlen=5)
character_gender = None
character_name = None

app = Flask(__name__)
app.secret_key = 'your-secret-key'  # Needed for session

# Main page 
@app.route('/')
def main_page():
    return render_template('main.html')

# chat page
@app.route('/current_chat', methods=["GET", "POST"])
def chat_page():
    if request.method == "POST":
        session['character'] = request.form.get("character")
    print(f"{session['character']}")
    if session['character'] == 'Aristotle':
        return render_template('current_chat_aristotle.html')
    elif session['character'] == 'Harriet_Tubman':
        return render_template('current_chat_harriet.html')
    else:
        return render_template('current_chat_harriet.html')


# Get the chatbot's response
@app.route('/get_response', methods=["GET", "POST"])
def get_response():
    query_text = request.form.get("query")
    character = session.get("character", "Aristotle")
    answer = generate_answer(query_text, query_list, character)
    query_list.append((query_text, answer.split("<br/>")[0]))
    return answer


if __name__ == '__main__':
    
    app.run(debug=True, port=9000) #run the app



