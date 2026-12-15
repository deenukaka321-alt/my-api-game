import os
import random
from flask import Flask, jsonify, request

app = Flask(__name__)

# ताश के पत्तों के नाम (1 से 13 तक)
CARDS = {
    1: "Ace (Ekka)", 2: "2", 3: "3", 4: "4", 5: "5",
    6: "6", 7: "7", 8: "8", 9: "9", 10: "10",
    11: "Jack (Gulam)", 12: "Queen (Begum)", 13: "King (Badshah)"
}

@app.route('/')
def home():
    return jsonify({
        "game": "Dragon Tiger API Game",
        "how_to_play": "URL ke aage /play?choice=dragon ya /play?choice=tiger ya /play?choice=tie likhein"
    })

@app.route('/play')
def play_dragon_tiger():
    user_choice = request.args.get('choice', '').lower()
    
    if user_choice not in ['dragon', 'tiger', 'tie']:
        return jsonify({
            "error": "Sahi option chunein: dragon, tiger, ya tie. Jaise: /play?choice=dragon"
        })
    
    # Dragon aur Tiger ke liye random patte (1 se 13)
    dragon_val = random.randint(1, 13)
    tiger_val = random.randint(1, 13)
    
    # Winner तय करना
    if dragon_val > tiger_val:
        winner = "dragon"
    elif tiger_val > dragon_val:
        winner = "tiger"
    else:
        winner = "tie"
        
    # चेक करें कि यूजर जीता या हारा
    if user_choice == winner:
        result = "Jeet Gaye!"
    else:
        result = "Haar Gaye!"
        
    return jsonify({
        "aapki_choice": user_choice.upper(),
        "dragon_card": CARDS[dragon_val],
        "tiger_card": CARDS[tiger_val],
        "winner": winner.upper(),
        "result": result
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
