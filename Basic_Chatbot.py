import random
import time

RULES = {
    "hello": ["Hi!", "Hello!", "Hey there!"],
    "how are you": ["I'm fine, thanks!", "Doing well — you?"],
    "bye": ["Goodbye!", "See you later!", "Take care!"],
    "thanks": ["You're welcome!", "No problem!", "Happy to help!"],
}

DEFAULT = [
    "Sorry, I didn't understand that. Try 'hello', 'how are you', or 'bye'.",
    "I can respond to simple phrases: 'hello', 'how are you', 'bye', 'thanks'."
]

def respond(text):
    t = text.lower().strip()
    
    if t in RULES:
        return random.choice(RULES[t])
    if "hello" in t or "hi" in t or "hey" in t:
        return random.choice(RULES["hello"])
    if "how are" in t or "how're" in t or "how r u" in t:
        return random.choice(RULES["how are you"])
    if "thank" in t or "tnx" in t:
        return random.choice(RULES["thanks"])
    if "bye" in t or "goodbye" in t:
        return random.choice(RULES["bye"])
    return random.choice(DEFAULT)

def main():
    print("Simple rule-based chatbot. Type 'exit' to quit.")
    while True:
        msg = input("You: ").strip()
        if not msg:
            continue
        if msg.lower() in ("exit", "quit"):
            print("Bot: Bye!")
            break
        reply = respond(msg)
        time.sleep(0.3)
        print("Bot:", reply)

if __name__ == "__main__":
    main()
