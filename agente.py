from groq import Groq
from config import GROQ_API_KEY, MODEL
from memory import Memory

class GroqAgent:
    def __init__(self):
        self.client = Groq(api_key=GROQ_API_KEY)
        self.memory = Memory()

        self.system_prompt = (
            "Você é um agente de IA que tira dúvidas de forma clara, objetiva "
            "e didática. Sempre explique passo a passo quando necessário."
        )
    
    def ask(self, question: str) -> str:
        self.memory.add("user", question)

        messages = [
            {
                "role": "system",
                "content": self.system_prompt
            },
            *self.memory.get()
        ] 

        response = self.client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.3
        )

        answer = response.choices[0].message.content
        self.memory.add("assistant", answer)

        return answer