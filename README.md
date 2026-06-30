# 🤖 DecodeLabs Rule-Based AI Chatbot

**Industrial Training Kit — Artificial Intelligence | Project 1 | Batch 2026**
**Powered by DecodeLabs**

A complete, modular, rule-based AI chatbot built entirely with Python control
flow — `if/else` logic, dictionaries (hash maps), and loops. No machine
learning or external APIs are used: every response is fully traceable and
deterministic, making this project a practical demonstration of the
"Logic Engine" that underlies all AI guardrail and rule-based systems.

---

## 📖 Project Introduction

This project simulates basic human interaction through pure programmatic
decision-making. It is the foundation phase of the DecodeLabs AI Engineer
track — before building systems that learn (Project 2 and beyond), interns
must master how to teach a machine through explicit, deterministic rules.

---

## ✨ Features

### Core Features (Required by Project Spec)
- ✔ Rule-based AI using `if/else` decision making
- ✔ Continuous input loop (`while True`)
- ✔ Greeting handling
- ✔ Exit commands (clean break)
- ✔ Unknown input / fallback handling
- ✔ Clean, modular, commented code

### Advanced Features
- ✔ 40+ supported commands
- ✔ Random greetings, jokes, and motivational quotes
- ✔ Date, time, day, month, year lookup
- ✔ Calculator (add / subtract / multiply / divide)
- ✔ Square, cube, prime checker, factorial
- ✔ Multiplication tables
- ✔ Age calculator
- ✔ Password generator
- ✔ Rock–Paper–Scissors
- ✔ Number guessing game
- ✔ Dice roller & coin toss
- ✔ Help / menu system
- ✔ Chat history tracking and saving to file
- ✔ Colored terminal output
- ✔ Emoji support
- ✔ Typing & loading animations
- ✔ Robust error handling
- ✔ Fully modular architecture (separate files for logic, data, and utilities)

---

## 📂 Project Structure

```
Rule_Based_AI_Chatbot/
│
├── chatbot.py              # Main chatbot (entry point, intent routing)
├── responses.py            # All chatbot response data (knowledge base)
├── utils.py                # Utility functions (calculator, games, helpers)
├── chatbot_logo.py         # ASCII logo / branding
├── requirements.txt        # Dependencies (standard library only)
├── README.md                # Project documentation (this file)
├── LICENSE                  # MIT License
├── screenshots/              # Sample run screenshots
└── report/
      └── Project_Report.pdf  # Full project report
```

---

## 🛠 Installation

1. Make sure you have **Python 3.8+** installed.
2. Clone or download this repository.
3. No external dependencies are required (standard library only).

```bash
git clone <your-repo-url>
cd Rule_Based_AI_Chatbot
```

---

## ▶️ How to Run

```bash
python chatbot.py
```

Then type `help` at any time to see the full list of commands.

---

## 💬 Example Commands

```
hello
how are you
what is your name
help
time
date
joke
motivate me
python
ai
calculator
square 5
prime 7
factorial 5
table 6
age 2000
password 16
guess number
rock
dice
coin
history
save chat
clear
exit
```

---

## 🧱 Technologies Used

- **Language:** Python 3
- **Libraries:** `random`, `string`, `time`, `sys`, `datetime` (all standard library)
- **Architecture:** Modular, rule-based (IPO: Input → Process → Output)
- **Core Data Structure:** Dictionaries (hash maps) for O(1) intent lookup,
  replacing a slow, hard-to-maintain `if-elif` ladder

---

## 🖼 Screenshots

See the `screenshots/` folder for sample runs:
- `home.png` — startup banner
- `chatting.png` — sample conversation
- `exit.png` — exit flow

---

## 🚀 Future Improvements

- Upgrade to NLP-based intent matching using sentence embeddings
  (semantic similarity instead of exact-match keys)
- Add a GUI or web interface (Flask/Streamlit)
- Persist chat history to a database
- Hybrid architecture: fall back to an LLM when no rule matches
  (rule-based reliability + generative flexibility)

---

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

---

## 📞 Contact

**DecodeLabs**
📞 +91 89330 06408
✉ decodelabs.tech@gmail.com
🌎 www.decodelabs.tech
📍 Greater Lucknow, India
