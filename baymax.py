from langchain_ollama import OllamaLLM

def myllm(user_input):
    llm = OllamaLLM(model="llama3.1")
    response = llm.invoke(user_input)
    return response


if __name__ == "__main__":
    print("Welcome to Baymax Terminal Chatbot. Type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        response = myllm(user_input)
        print("Bot:", response)
