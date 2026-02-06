from agente import GroqAgent

agent = GroqAgent()

print("Agente Groq iniciado (digite 'sair' para encerrar o programa)\n")

while True:
    question = input("Você: ")
    if question.lower() == 'sair':
        break

    response = agent.ask(question)
    print("\nAgente:", response, "\n")