import re

# --- Data Collection: Question-Answer pairs (expandable) ---
qa_pairs = [
    (["hi", "hello", "hey"], "Hello! How can I help you today?"),
    (["how are you", "how are things"], "I'm a chatbot, but I'm here to help you!"),
    (["weather", "temperature"], "I'm not connected to real weather data, but it's always sunny here!"),
    (["what is your name", "who are you"], "I'm a simple chatbot designed for basic conversations."),
    (["goodbye", "bye", "see you"], "Goodbye! Have a nice day!"),
]

# --- NLP Techniques: Simple tokenization and keyword extraction ---
def preprocess(text):
    # Lowercase and remove non-alphanumeric characters
    text = text.lower()
    tokens = re.findall(r'\w+', text)
    return tokens

# --- Rule-Based System: Pattern matching using keywords ---
def get_response(user_input):
    tokens = preprocess(user_input)
    for patterns, response in qa_pairs:
        for pattern in patterns:
            # Very basic keyword matching
            pattern_tokens = preprocess(pattern)
            if set(pattern_tokens).issubset(tokens):
                return response
    return "Sorry, I didn't understand that. Can you rephrase?"

# --- User Interface: Simple command-line loop ---
def chatbot():
    print("Chatbot: Hi! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['bye', 'goodbye', 'exit']:
            print("Chatbot: Goodbye! Have a nice day!")
            break
        response = get_response(user_input)
        print(f"Chatbot: {response}")

if __name__ == "__main__":
    chatbot()