
import string

# Function to generate chatbot replies
def chatbot_response(user_input):

    user_input = user_input.lower().strip()

    # Remove punctuation and handle extra spaces
    user_input = user_input.translate(
        str.maketrans(string.punctuation, " " * len(string.punctuation))
    )
    user_input = " ".join(user_input.split())

    if user_input in ["hello", "hi", "hey"]:
        return "Hi! How can I help you?"

    elif user_input in ["how are you", "how are you doing"]:
        return "I'm fine, thanks! How about you?"

    elif user_input in ["i am fine", "im fine", "i am fine thanks",
                         "i am fine thankks"]:
        return "Glad to hear that!"

    elif user_input in ["what is your name", "your name"]:
        return "I am a Python chatbot."

    elif user_input == "what can you do":
        return "I can chat with you and answer simple questions."

    elif user_input in ["thank you", "thanks", "thankks"]:
        return "You're welcome!"

    elif user_input in ["bye", "goodbye"]:
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I don't understand that."


# Main program
print("================================")
print("       BASIC CHATBOT")
print("================================")
print("Chatbot: Hello! Welcome!")
print("Type 'bye' to end the conversation.")

while True:

    user_input = input("\nYou: ")

    response = chatbot_response(user_input)

    print("Chatbot:", response)

    if user_input.lower().strip() in ["bye", "goodbye"]:
        break

print("Chat ended. Thank you!")
