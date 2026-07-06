from flask import Flask, render_template, request, jsonify
from utils import ai

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['GET', 'POST'])
def chat():
    if request.method == 'POST':
        # Accept either JSON or standard form submit
        if request.is_json:
            data = request.get_json()
            question = data.get('question', '')
        else:
            question = request.form.get('question', '')
            
        answer = ai.answer_question(question)
        
        if request.is_json:
            return jsonify({
                'question': question,
                'answer': answer
            })
        return render_template('chat.html', question=question, answer=answer)
        
    return render_template('chat.html')

@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    if request.method == 'POST':
        if request.is_json:
            data = request.get_json()
            topic = data.get('topic', '')
            num_questions = int(data.get('num_questions', 3))
        else:
            topic = request.form.get('topic', '')
            num_questions = int(request.form.get('num_questions', 3))
            
        questions = ai.generate_quiz(topic, num_questions)
        
        if request.is_json:
            return jsonify({
                'topic': topic,
                'questions': questions
            })
        return render_template('quiz.html', topic=topic, questions=questions)
        
    return render_template('quiz.html')

@app.route('/summarize', methods=['GET', 'POST'])
def summarize():
    if request.method == 'POST':
        if request.is_json:
            data = request.get_json()
            text = data.get('text', '')
        else:
            text = request.form.get('text', '')
            
        summary_data = ai.summarize_text(text)
        
        if request.is_json:
            return jsonify(summary_data)
        return render_template('summarize.html', text=text, **summary_data)
        
    return render_template('summarize.html')

@app.route('/roadmap', methods=['GET', 'POST'])
def roadmap():
    if request.method == 'POST':
        if request.is_json:
            data = request.get_json()
            topic = data.get('topic', '')
        else:
            topic = request.form.get('topic', '')
            
        path_data = ai.generate_learning_path(topic)
        
        if request.is_json:
            return jsonify(path_data)
        return render_template('roadmap.html', topic=topic, path_data=path_data)
        
    return render_template('roadmap.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
