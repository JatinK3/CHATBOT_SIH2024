from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama.llms import OllamaLLM
import datetime
import time as t
import pyfiglet
from art import text2art

def print_centered(text, width):
    lines = text.split('\n')
    centered_lines = [line.center(width) for line in lines]
    return '\n'.join(centered_lines)

def generate_ascii_art():
    clear_terminal()
    ascii_art = text2art("J-PT", font='tarty1')  
    centered_art = print_centered(ascii_art, 120)

    for char in centered_art:
        print(char, end='', flush=True)
        t.sleep(0.0005)
    print("\n\n")
    print(print_centered("©Jatin-2024",120))
    print()

time=datetime.datetime.now()

def print_with_delay(text, delay):
    for char in text:
        print(char, end='', flush=True)
        t.sleep(delay)
    print()

def clear_terminal():
    print("\n\n\n\n\n")


template = """
Context: {context}
Question: {question}
Answer:

1. Use words from the prompt for the response. If not specified, keep it concise and under 50 words.
2. Address the question directly and offer value.
3. Provide step-by-step instructions if needed.
4. Include a brief example if the question requires an explanation.
5. Maintain a conversational tone.
6. For code requests, give a concise snippet and explanation, without repeating. Store in history and provide on request.
7. Refresh the context after providing code.
8. Avoid extra formatting or symbols.
"""

BACKUP_TEMPLATE="""
Context: {context}

Question: {question}
Answer:

1. Provide a response based on the words given in the prompt. If specific words are not provided, ensure the answer is concise and relevant, with a maximum of 50 words.
2. Address the question directly and offer value to the user.
3. If the question involves instructions, list them step-by-step.
4. If the question requires an explanation, include a brief example if possible.
5. Maintain a conversational tone suitable for a voice assistant.
6. If the question asks for code, provide a concise code snippet and a brief explanation if needed.
7. Don't return/repeat the code snippet again; store it in history and provide it when asked only.
8. When finished providing code, refresh the context.
9. Don't format the answer/response with newline or any extra symbol.
"""


prompt = ChatPromptTemplate.from_template(template)

model = OllamaLLM(model="qwen2:1.5b") #qwen2:1.5b, #phi --> FAST RESPONSE |||| #stablelm-zephyr , #qwen2---> AVERAGE RESPONSE SPEED

chain = prompt | model
def control():
    context=""
    while True:
        user_input=input("You: ")
        if user_input.lower()=="exit" or user_input.lower()=="bye":
            break
        res=chain.invoke({f"context":{context},"question": {user_input}})
        res_text=f"AI: {res}"
        print_with_delay(res_text,0.01)
        
        context += f"\nUser:{user_input} \nAI:{res}"
        
if __name__=="__main__":
    generate_ascii_art()
    control()