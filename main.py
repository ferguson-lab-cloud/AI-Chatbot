from flask import Flask,render_template, request, jsonify
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

#1 . setup
load_dotenv()
app = Flask(__name__)
llm = ChatOpenAI(model='gpt-4o-mini',temperature=0.7)
print("LLM initialized")

#2. Memory 
chat_history= [SystemMessage(content="You are a funny and helpful assistant.")]

#3. Define our routes
@app.route('/')
def home(): 
    # This server our HTML file
    return render_template('index.html')

@app.route('/test')# the only time you use just a "/" is when you return the home page
def test():
    return render_template('test.html')    

@app.route("/chat", methods=["POST"])
def chat():

    data = request.json
    user_message = data.get("message")
    print(f"incoming user message: {user_message}")

    chat_history.append(HumanMessage(content=user_message))
    response = llm.invoke(chat_history)
    chat_history.append(AIMessage(content=response.content))
    print(f"model replied: {response.content}")

    return jsonify({"reply": response.content})

if __name__ == "__main__":
    app.run(debug=True)


# //