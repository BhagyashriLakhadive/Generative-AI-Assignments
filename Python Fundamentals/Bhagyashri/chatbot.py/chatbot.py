
from datetime import datetime

exit_commands = [
    "bye", "goodbye", "exit", "quit", "bye for now",
    "hi bye", "hello bye", "hey bye",
    "hi goodbye", "hello goodbye", "hey goodbye",
    "hi exit", "hello exit", "hey exit"
]


def clean_input(text):
    text = text.lower().strip()

    for symbol in ".,!?;:":
        text = text.replace(symbol, " ")

    return " ".join(text.split())


def chatbot_response(user_input):
    text = clean_input(user_input)
    words = text.split()
    responses = []

    if not text:
        return "Please enter a message."

    if text in exit_commands:
        return "Goodbye! Have a great day."

    greeting = "hi" in words or "hello" in words or "hey" in words

    # Remove the greeting at the start to check the actual request.
    request = text
    if words[0] in ["hi", "hello", "hey"]:
        request = " ".join(words[1:])

    # Use separate if statements to answer more than one topic.
    if "python" in words:
        responses.append("Python is a programming language.")

    if "genai" in words or "generative ai" in text:
        responses.append("GenAI is used to generate new content.")

    now = datetime.now()
    both = "date and time" in text or "time and date" in text

    if both or "current time" in text or request in [
        "time", "what is the time", "what time is it", "tell me the time"
    ]:
        responses.append(f"The current time is {now.strftime('%I:%M %p')}.")

    if both or "current date" in text or request in [
        "date", "today", "today's date", "what is the date",
        "what is today's date", "what is the date today", "tell me the date"
    ]:
        responses.append(f"Today's date is {now.strftime('%d %B %Y')}.")

    if request in ["who are you", "what are you", "what is your name"]:
        responses.append("I am a rule-based chatbot for basic Python and GenAI questions.")

    if request in ["help", "help me", "what can you do", "show help"]:
        responses.append(
            "You can ask me about:\n"
            "- Python\n- Generative AI\n- Current date and time\n"
            "- Who are you?\n"
            "Type 'bye' or 'exit' to end the conversation."
        )

    if responses:
        if greeting:
            responses.insert(0, "Hello!")
        return "\n".join(responses)

    if greeting:
        return "Hello! How can I help you?"

    elif text in ["thanks", "thank you"]:
        return "You're welcome!"

    else:
        return "Sorry, I don't understand that. Type 'help' to see supported topics."


if __name__ == "__main__":
    print("Welcome to Python Rule-Based Chatbot!")
    print("Type 'help' to see supported topics or 'bye' to exit.\n")

    while True:
        question = input("You: ")
        answer = chatbot_response(question)
        print("Bot:", answer)

        if clean_input(question) in exit_commands:
            break
