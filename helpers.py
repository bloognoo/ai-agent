def generate_content(client, messages) :
    return client.chat.completions.create(
        model="openrouter/free",
        messages=messages
    )

