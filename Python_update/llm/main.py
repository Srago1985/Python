from ollama import chat

def chat_request(message):
    stream = chat(
    model='phi3',
    messages=message,
    stream=True,
    )

    parts = []
    for chunk in stream:
        content = chunk['message']['content']
        parts.append(content)
        print(content, end='', flush=True)
    full_response = ''.join(parts)
    print()
    print('*'*40)
    return full_response


def main():
    message = [{'role': 'system', 'content': 'you are a helpful assistant. use no more than two sentences.'}]
    print('Type "exit" to quit the chat')
    while True:
        user_input = input('You: ')
        if user_input.lower() == 'exit' or user_input.lower() == 'учше':
            break
        message.append({'role': 'user', 'content': user_input})
        print('Assistant: ', end='', flush=True)
        response = chat_request(message)
        message.append({'role': 'assistant', 'content': response})

if __name__ == '__main__':
    main()