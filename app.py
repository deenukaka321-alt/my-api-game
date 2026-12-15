import os
import random
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "API Game Taiyaar Hai!",
        "how_to_play": "Khelne ke liye URL ke aage /guess?number=5 likhein (1 se 10 ke beech)"
    })

@app.route('/guess')
def guess_number():
    user_guess = request.args.get('number', type=int)
    secret_number = random.randint(1, 10)
    
    if user_guess is None:
        return jsonify({"error": "Kripya 1 se 10 ke beech koi number dein. Jaise: /guess?number=7"})
    
    if user_guess == secret_number:
        result = "Jeet Gaye! Sahi number tha."
    else:
        result = "Haar Gaye! Dobara try karein."
        
    return jsonify({
        "aapka_number": user_guess,
        "computer_ka_number": secret_number,
        "result": result
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
