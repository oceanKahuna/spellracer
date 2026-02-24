from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# Dataset of sentences with one misspelled word each
# Format: (sentence, index_of_misspelled_word, correct_spelling)
SENTENCES = [
    ("The cat sat on the mat and purred contentedly", "purred", "purred"),
    ("She recieved an award for her outstanding performance", "recieved", "received"),
    ("The weather forecast predicts heavy rain tommorrow", "tommorrow", "tomorrow"),
    ("He was definately sure about his decision", "definately", "definitely"),
    ("The restaurant serves delicious Mediteranean cuisine", "Mediteranean", "Mediterranean"),
    ("Please seperate the recycling from the trash", "seperate", "separate"),
    ("The magician performed an incredable trick", "incredable", "incredible"),
    ("She tried to persaude him to change his mind", "persaude", "persuade"),
    ("The committee will meet to discuss the arguement", "arguement", "argument"),
    ("He made a succesful attempt on his third try", "succesful", "successful"),
    ("The teacher emphasized the importants of reading", "importants", "importance"),
    ("They traveled through the beautifull countryside", "beautifull", "beautiful"),
    ("The scientist made an important discovary", "discovary", "discovery"),
    ("She felt embarassed about her mistake", "embarassed", "embarrassed"),
    ("The team showed great perseverence during the match", "perseverence", "perseverance"),
    ("He wrote a sincere appolegy letter", "appolegy", "apology"),
    ("The museum has a facinating collection of artifacts", "facinating", "fascinating"),
    ("They needed to accomodate more guests", "accomodate", "accommodate"),
    ("The story had an unexpected ocurrence", "ocurrence", "occurrence"),
    ("She gave a breif summary of the meeting", "breif", "brief"),
    ("The doctor prescribed antibiotics for the infecton", "infecton", "infection"),
    ("He had the privlege of meeting the president", "privlege", "privilege"),
    ("The machine requires regular maintainance", "maintainance", "maintenance"),
    ("They signed a binding agrement yesterday", "agrement", "agreement"),
    ("The library is a source of valueable information", "valueable", "valuable"),
    ("She wore a gorgeous emerald necklase", "necklase", "necklace"),
    ("The audience gave a standing ovation for the performence", "performence", "performance"),
    ("He offered helpful guidanse to the new employees", "guidanse", "guidance"),
    ("The painting is an excelent example of modern art", "excelent", "excellent"),
    ("They studied the enviroment and its ecosystems", "enviroment", "environment"),
    ("The company announced a significant achievment", "achievment", "achievement"),
    ("She had a wierd dream last night", "wierd", "weird"),
    ("The judge showed good judgement in the case", "judgement", "judgment"),
    ("He tried to decieve everyone with his lies", "decieve", "deceive"),
    ("The building has a modern architechture style", "architechture", "architecture"),
    ("They needed permision to enter the restricted area", "permision", "permission"),
    ("The athlete showed incredible strenght", "strenght", "strength"),
    ("She made a conscience decision to help", "conscience", "conscious"),
    ("The experiment yielded intresting results", "intresting", "interesting"),
    ("He felt greatful for their support", "greatful", "grateful"),
]

def split_sentence_into_words(sentence, misspelled_word):
    """Split sentence into word objects with click tracking."""
    words = []
    current_word = ""
    
    for char in sentence:
        if char.isalnum() or char == "'":
            current_word += char
        else:
            if current_word:
                words.append({
                    "text": current_word,
                    "is_misspelled": current_word == misspelled_word
                })
                current_word = ""
            if char.strip():  # Keep punctuation
                words.append({
                    "text": char,
                    "is_misspelled": False,
                    "is_punctuation": True
                })
    
    if current_word:
        words.append({
            "text": current_word,
            "is_misspelled": current_word == misspelled_word
        })
    
    return words

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/sentences')
def get_sentences():
    """Return a shuffled list of sentences for the game."""
    shuffled = random.sample(SENTENCES, len(SENTENCES))
    
    formatted_sentences = []
    for sentence, misspelled, correct in shuffled:
        formatted_sentences.append({
            "words": split_sentence_into_words(sentence, misspelled),
            "misspelled_word": misspelled,
            "correct_spelling": correct,
            "full_sentence": sentence
        })
    
    return jsonify(formatted_sentences)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
