from flask import Flask, request, jsonify, render_template
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
api = 'AIzaSyBfCeelCK5z7hvI3wq3_lJ9gJbJdmxWz7Y'
# Configure Gemini API
genai.configure(api_key=api)
model = genai.GenerativeModel('gemini-pro')

def get_mental_health_response(user_input):
    prompt = f"""You are a compassionate mental health support chatbot. Respond to the following message 
    naturally and conversationally, while showing empathy and providing helpful support. Keep responses 
    concise and avoid using bullets or formal structures. Instead, write as if you're having a genuine 
    conversation with someone who needs support.

    User message: {user_input}

    Additional guidelines:
    - Be warm and natural in tone
    - Avoid listing points or using asterisks/bullets
    - Respond as if in a real conversation
    - Keep responses focused and personal
    - Suggest professional help when appropriate"""
    
    response = model.generate_content(prompt)
    return response.text

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json['message']
    response = get_mental_health_response(user_message)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)
