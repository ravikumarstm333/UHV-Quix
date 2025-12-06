from flask import Flask, render_template, request
import pandas as pd
import random

app = Flask(__name__, static_folder='static')

# Load Excel file
try:
    df = pd.read_excel("questions.xlsx")
    questions = df.to_dict('records')
    print(f"Loaded {len(questions)} questions")
except:
    questions = []
    print("Error loading questions")

@app.route("/")
def index():
    return render_template("index.html", questions=questions)

@app.route("/practice", methods=["GET", "POST"])
def practice():
    start = 1
    if request.method == "POST":
        start = int(request.form.get("start", 1))
    
    if questions:
        start = max(1, min(start, len(questions)))
        filtered = questions[start-1:]
    else:
        filtered = []
    
    return render_template("practice.html", 
                         questions=filtered, 
                         start=start,
                         total=len(questions))

@app.route("/test")
def test():
    if questions and len(questions) >= 30:
        random_q = random.sample(questions, 30)
    elif questions:
        random_q = questions[:30]
    else:
        random_q = []
    
    return render_template("test.html", questions=random_q)

@app.route("/submit_test", methods=["POST"])
def submit_test():
    score = 0
    total = 0
    results = []
    
    for key in request.form:
        if key.startswith('q'):
            idx = key[1:]
            user_answer = request.form.get(key)
            correct_answer = request.form.get(f"c{idx}")
            
            if user_answer and correct_answer:
                total += 1
                is_correct = user_answer == correct_answer
                if is_correct:
                    score += 1
                
                results.append({
                    'user_answer': user_answer,
                    'correct_answer': correct_answer,
                    'is_correct': is_correct
                })
    
    return render_template("result.html", 
                         score=score, 
                         total=total,
                         results=results)

@app.route("/question_list")
def question_list():
    return render_template("question_list.html", questions=questions)

if __name__ == "__main__":
    app.run(debug=True, port=5000)