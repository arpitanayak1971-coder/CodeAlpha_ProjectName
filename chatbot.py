#Basic Rule-Based Chatbot
#CodeAlpha Python Internship
print("===================================")
print("       SIMPLE CHATBOT")
print("===================================")
print("Type 'bye' in  anytime to end the chat.")
print()

while True:                

    # Taking input from the user
    user_message = input("You : ").lower()

    # Greeting
    if user_message == "hello" or user_message == "hi":
        print("Bot : Hello! Nice to meet you.")

    # Asking about chatbot
    elif user_message == "who are you":
        print("Bot : I am a simple Python chatbot.")

    # Asking name
    elif user_message == "what is your name":
        print("Bot : My name is ChatBot.")

    # Asking how are you
    elif user_message == "how are you":
        print("Bot : I am doing great. Thank you for asking.")

    # Asking time
    elif user_message == "time":
        print("Bot : Sorry, I cannot tell the current time.")

    # Asking date
    elif user_message == "date":
        print("Bot : Sorry, I cannot tell today's date.")

    # Asking purpose
    elif user_message == "what can you do":
        print("Bot : I can answer a few simple questions.")

    # Thank you message
    elif user_message == "thank you":
        print("Bot : You are welcome!")

    # Goodbye
    elif user_message == "bye":
        print("Bot : Goodbye! Have a nice day.")
        break

    # Default response
    else:
        print("Bot : Sorry, I did not understand that. Please try another question!!.")

print()
print("Chat Ended Successfully.")
