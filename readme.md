# 🏁 SpellRacer

A fast-paced spelling game where you race against the clock to identify misspelled words!

## About

SpellRacer challenges you to find misspelled words in sentences within 60 seconds. Each sentence contains exactly one misspelling - click on it to score points!

## Features

- **60-second timer** - Race against the clock
- **Interactive gameplay** - Click on words to select them
- **Instant feedback** - Green for correct, red for incorrect
- **Detailed results** - See your performance and learn correct spellings
- **40+ sentences** - Varied difficulty levels
- **Beautiful UI** - Modern, gradient design with smooth animations

## How to Play

1. Click "Start Game" to begin
2. Read each sentence carefully
3. Click on the word you think is misspelled
4. Watch as it highlights green (correct) or red (incorrect)
5. Continue until time runs out or you've completed all sentences
6. Review your results and learn the correct spellings!

## Installation

1. Clone this repository:
```bash
git clone https://github.com/oceanKahuna/spellracer.git
cd spellracer
```

2. Install dependencies using `uv` (recommended - fast!):
```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install flask werkzeug
```

**Alternative with pip:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Running the Game

1. Start the Flask server:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Click "Start Game" and enjoy!

## Technologies Used

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Design**: Gradient backgrounds, smooth animations, responsive layout

## Game Mechanics

- ✅ **Correct answer**: Word highlights green, score increases, move to next sentence
- ❌ **Incorrect answer**: Word highlights red, no score, move to next sentence
- ⏱️ **Timer**: 60 seconds to identify as many misspellings as possible
- 📊 **Results**: Detailed breakdown of your performance with correct spellings

## Future Enhancements

- Difficulty levels (easy, medium, hard)
- Leaderboard and score tracking
- More sentence categories
- Multiplayer mode
- Sound effects and music

## Contributing

Feel free to fork this project and submit pull requests with improvements!

## License

MIT License - Feel free to use this project for your portfolio or learning purposes.

## Author

Created by oceanKahuna as a portfolio project.

---

Happy spelling! 🎯
