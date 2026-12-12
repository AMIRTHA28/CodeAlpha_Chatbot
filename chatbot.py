# Task 4: Retrieval-Based Chatbot (simple version)

# Predefined input patterns (keywords) and their replies
responses = {
    "hello": "Hello! How can I help you today?",
    "hi": "Hi there! How can I help you?",
    "timing": "We are open from 9 AM to 6 PM, Monday to Saturday.",
    "price": "Our prices start from Rs.100. Please check the website for details.",
    "contact": "You can contact us at support@example.com.",
    "thanks": "You're welcome! Have a great day!",
    "bye": "Goodbye! Visit us again."
}

def get_reply(user_message):
    # Make the message lowercase and remove punctuation
    message = user_message.lower()
    for ch in "?!.,":
        message = message.replace(ch, "")

    # Split the message into words
    words = message.split()

    # Look for a keyword we know
    for keyword in responses:
        if keyword in words:
            return responses[keyword]

    # No keyword found
    return "Sorry, I did not understand. Please ask about timing, price or contact."

# Chat loop
print("Chatbot: Hi! Type 'bye' to exit.")
while True:
    user = input("You: ")
    print("Chatbot:", get_reply(user))
    if "bye" in user.lower():
        break
