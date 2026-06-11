from chatbot.medical_ai import medical_ai

print("EHRS AI Started")

while True:
    user = input("You: ")
    if user.lower() == "exit":
        break
    print(medical_ai(user))
