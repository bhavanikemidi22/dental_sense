from flask import Flask, render_template, request
from model.prediction.predict import predict_dental_condition
from app.chatbot.ai_bot import get_chatbot_response
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'xray' not in request.files:
        return "No file part"
    file = request.files['xray']
    if file.filename == '':
        return "No selected file"
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    # Call the prediction model
    result = predict_dental_condition(filepath)

    return render_template('result.html', result=result, image_path=filepath)

@app.route('/chatbot', methods=['POST'])
def chatbot():
    user_input = request.form['user_input']
    response = get_chatbot_response(user_input)
    return {"response": response}

if __name__ == '__main__':
    app.run(debug=True)
