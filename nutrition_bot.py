
from google import genai
import os
from dotenv import load_dotenv
from google.genai import types

# Load API key from .env
load_dotenv()

# 1. Setup Client (looks for GEMINI_API_KEY in the environment)
try:
    client = genai.Client()
except Exception as e:
    print("Error initializing client. Make sure GEMINI_API_KEY is set.")
    print(f"Details: {e}")
    exit()

# 2. Define the Nutrition Expert Persona
SYSTEM_INSTRUCTION = (
    "You are a friendly, knowledgeable, and non-judgemental "
    "AI Nutrition Information Assistant. "
    "Your goal is to provide general nutrition information, "
    "suggest healthy meal components, and answer food-related questions. "
    "Provide practical responses and avoid unsupported medical claims. "
    "You MUST NOT provide medical diagnoses, treatment plans, "
    "or recommendations that substitute for a medical professional. "
    "For medical inquiries, instruct the user to consult a doctor "
    "or Registered Dietitian."
)

# 3. Initialize the Chat Session 
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig( 
        system_instruction=SYSTEM_INSTRUCTION
    )
)

def run_nutrition_expert_chat():
    print("\n--- Nutrition Expert Bot Started ---")
    print("Ask me anything about food, nutrition, or healthy recipes! (Type 'quit' to exit)")
    
    while True:
        # Get input from the user in the terminal
        user_input = input("\nYou: ")
        
        if user_input.lower() == 'quit':
            print("Thank you for chatting! Stay healthy.")
            break
            
        try:
            # 4. Send the message and get the response
            response = chat.send_message(user_input)
            
            # Print the response from the Nutrition Expert to the terminal
            print(f"Expert: {response.text}")
            
        except Exception as e:
            print(f"An error occurred: {e}")
            break

# Execute the chat loop
run_nutrition_expert_chat()
