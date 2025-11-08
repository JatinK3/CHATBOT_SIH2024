from fastapi import FastAPI, Request, HTTPException,Form
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from pathlib import Path
import uvicorn
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama.llms import OllamaLLM
from langchain_community.llms import ollama


context=""
template = """
Context: {context}
Question: {question}
Answer:
"""
prompt = ChatPromptTemplate.from_template(template) 
cached_llm=OllamaLLM(model="phi")
chain= prompt | cached_llm

app=FastAPI()
max_turns = 5  # Keep only the last 5 exchanges

def update_context(message, response, context):
    conversation_history = context.strip().split('\n')
    conversation_history = conversation_history[-max_turns * 2:]
    updated_context = '\n'.join(conversation_history) + f"\nUser: {message}\nAI: {response}"
    return updated_context


@app.post("/submit")
def handle_query(message:str=Form(...)):
    global context
    if message:
        print(message)
        response = chain.invoke({"context": context, "question": message}).strip()
        context=update_context(message,response,context)
        print(response)
        return JSONResponse(content={"reply": response})

user={
    1:{
        "username":"Jatin", 
        "password":"Jatin@123"
    }
}

@app.get("/")
def Home():
    html_path = Path("LandingHome.html")
    html_content = html_path.read_text()
    return HTMLResponse(content=html_content)

@app.get("/landing")
def landing_page():
      html_path=Path("Chat.html")
      html_content=html_path.read_text()
      return HTMLResponse(content=html_content)

@app.get("/login")
def login(username: str = None, password: str = None):
    if username and password:
        for users in user.values():
            if users["username"] == username and users["password"] == password:
                # Redirect to landing page with username as a query parameter
                return RedirectResponse(f"/landing?username={username}", status_code=302)
        return RedirectResponse(url="/login?error=true", status_code=302)

    html_path = Path("Login.html")
    html_content = html_path.read_text()
    return HTMLResponse(content=html_content)

@app.get("/register")
def get_register():
    html_path = Path("Register.html")
    html_content = html_path.read_text()
    return HTMLResponse(content=html_content)


@app.post("/register")
def register_user(username: str = Form(...), password: str = Form(...)):
    new_user_id = len(user) + 1
    user[new_user_id] = {"username": username, "password": password}
    return RedirectResponse(url="/login", status_code=302)

if __name__=="__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)