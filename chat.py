from langchain_groq import ChatGroq
import requests

llm = ChatGroq(
    model="llama3-8b-8192",
    api_key="YOUR_VALID_GROQ_API_KEY"
)


def add_expense_api(item, amount, category):
    url = "http://127.0.0.1:8000/add_expense"
    data = {
        "item": item,
        "amount": amount,
        "category": category
    }
    response = requests.post(url, json=data)
    return response.json()


def handle_user_message(message):
    message = message.lower()
    
  
    if message.startswith("add expense"):
        parts = message.split()
        amount = float(parts[2])      
        item = parts[3]               
        category = parts[4]           
        api_response = add_expense_api(item, amount, category)
        return f"Expense added: {api_response}"


    response = llm.invoke(message) #This calls the Groq LLM to handle messages that are not calculations.
    return response.content

print("\nChatbot ready! Type your expense…\n")

while True:
    user_msg = input("You: ")
    reply = handle_user_message(user_msg)
    print("Bot:", reply)

