def validate_message(message):
    if not message.strip():
        return "Error: Message cannot be empty."

    return "Message accepted."


print(validate_message(""))
print(validate_message("Hello chatbot"))