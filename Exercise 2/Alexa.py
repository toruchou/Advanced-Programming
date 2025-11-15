import random
import os

# Grab jokes from the file
def read_jokes(path):
    collected = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            text = line.strip()
            if "?" in text:
                q, a = text.split("?", 1)
                collected.append((q + "?", a))
    return collected

# Pick one and show it
def show_joke(joke_list):
    q, a = random.choice(joke_list)
    print("\n" + q)
    input("Hit Enter for the punchline...")
    print(a + "\n")

# Main flow
def run():
    base = os.path.dirname(os.path.abspath(__file__))
    joke_path = os.path.join(base, "Jokes")

    jokes = read_jokes(joke_path)

    print("Hey! Type 'Alexa tell me a joke' if you want a joke, or 'quit' to leave.")

    while True:
        cmd = input(">> ").strip().lower()

        if cmd == "quit":
            print("See ya!")
            break
        elif cmd == "alexa tell me a joke":
            show_joke(jokes)
        else:
            print("Try 'Alexa tell me a joke' or 'quit'.")

if __name__ == "__main__":
    run()
