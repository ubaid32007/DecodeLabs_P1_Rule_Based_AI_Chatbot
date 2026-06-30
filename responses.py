"""
responses.py
Centralized knowledge base for the DecodeLabs Rule-Based AI Chatbot.
All static text responses live here so chatbot.py stays clean and
the content is easy to extend (just add new dictionary entries).
"""

GREETINGS = {
    "hello": ["Hi there! 👋 How can I help you today?", "Hey! Good to see you."],
    "hi": ["Hello! Welcome to DecodeLabs support.", "Hi! What can I do for you?"],
    "hey": ["Hey there!", "Hey hey, what's up?"],
    "good morning": ["Good morning! Hope you have a great day ahead. ☀️"],
    "good evening": ["Good evening! How was your day? 🌙"],
}

ABOUT = {
    "how are you": ["I'm just a bunch of if-else logic, but I'm doing great!",
                     "Running smoothly, thanks for asking!"],
    "what is your name": ["I'm RuleBot, your friendly rule-based AI chatbot."],
    "who made you": ["I was built as part of the DecodeLabs Industrial Training Kit, Project 1."],
    "who are you": ["I'm RuleBot — a rule-based AI assistant that answers using predefined logic."],
    "about": ["RuleBot is a rule-based AI chatbot built with pure Python control flow: "
              "if-else logic, dictionaries, and loops — no machine learning involved."],
    "version": ["RuleBot v1.0 — DecodeLabs Industrial Training Kit, 2026 Batch."],
    "developer info": ["Developed at DecodeLabs (www.decodelabs.tech), Greater Lucknow, India."],
}

KNOWLEDGE = {
    "python": ["Python is a high-level, beginner-friendly programming language "
               "widely used in AI, web development, and automation."],
    "what is python": ["Python is a high-level, beginner-friendly programming language "
                        "widely used in AI, web development, and automation."],
    "ai": ["AI stands for Artificial Intelligence — machines designed to "
           "simulate human-like decision-making."],
    "what is ai": ["AI stands for Artificial Intelligence — machines designed to "
                   "simulate human-like decision-making."],
    "machine learning": ["Machine Learning is a subset of AI where systems learn "
                          "patterns from data instead of following fixed rules."],
    "what is machine learning": ["Machine Learning is a subset of AI where systems learn "
                                  "patterns from data instead of following fixed rules."],
    "deep learning": ["Deep Learning uses multi-layered neural networks to learn "
                       "complex patterns, and is a subset of Machine Learning."],
    "what is deep learning": ["Deep Learning uses multi-layered neural networks to learn "
                               "complex patterns, and is a subset of Machine Learning."],
    "chatbot": ["A chatbot is a program that simulates conversation. This one is "
                "'rule-based', meaning it uses fixed if-else / dictionary logic, "
                "not a trained model."],
    "what is a chatbot": ["A chatbot is a program that simulates conversation. This one is "
                          "'rule-based', meaning it uses fixed if-else / dictionary logic, "
                          "not a trained model."],
    "weather": ["I can't check live weather yet, but I hope it's nice outside! 🌤️"],
    "what is the weather": ["I can't check live weather yet, but I hope it's nice outside! 🌤️"],
}

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "I told my computer I needed a break, and it said: 'No problem, I'll go to sleep.'",
    "Why do Python programmers wear glasses? Because they can't C!",
    "There are 10 types of people in the world: those who understand binary and those who don't.",
    "Why did the developer go broke? Because they used up all their cache.",
]

QUOTES = [
    "The best way to predict the future is to create it.",
    "Success is the sum of small efforts repeated day in and day out.",
    "Code is like humor. When you have to explain it, it's bad.",
    "Don't watch the clock; do what it does. Keep going.",
    "First, solve the problem. Then, write the code.",
]

HELP_TEXT = """
Here are some things you can try:

  Greetings     -> hello, hi, hey, good morning, good evening
  About Me      -> how are you, what is your name, who made you, about, version
  Knowledge     -> python, ai, machine learning, deep learning, chatbot, weather
  Fun           -> joke, motivate me / quote
  Date & Time   -> time, date, day, month, year
  Tools         -> calculator, square <n>, cube <n>, prime <n>, factorial <n>,
                   table <n>, age <birth_year>, password <length>
  Games         -> guess number, rock paper scissors <choice>, dice, coin
  Chat          -> history, save chat, clear
  Exit          -> exit, quit, bye
"""

WELCOME_BANNER = r"""
====================================================
          🤖 DecodeLabs AI Chatbot
====================================================

Hello!
I am your Rule-Based AI Assistant.

Type "help" to view commands.

----------------------------------------------------
"""

FALLBACK_RESPONSES = [
    "I do not understand that yet. Type 'help' to see what I can do.",
    "Hmm, I'm not trained on that. Try 'help' for a list of commands.",
    "Sorry, that's outside my rule set. Type 'help' for options.",
]

KEYWORD_RULES = [
    (["sad", "upset", "depressed"], "I'm sorry you're feeling that way. I'm just a simple bot, but I'm here to chat."),
    (["love", "like you"], "Aww, that's sweet of you to say!"),
    (["thank"], "You're welcome! Happy to help. 😊"),
]
