from openai import OpenAI
from dotenv import load_dotenv
import os

# base_url = "https://openrouter.ai/api/v1",
     
# API_Key = ""
load_dotenv()
agent = OpenAI(

    base_url = "https://openrouter.ai/api/v1",
    # api_key= ""
    api_key = os.getenv("SHIVAM_API_KEY")
)

print("Hi, welcome to Shivam's AI teacher. Feel free to ask me any question about AI here.")
prompt = input("[You] : ")


print("Thinking...")
response = agent.chat.completions.create(

    # model= "nvidia/nemotron-3.5-lightning:free",
    model = "nvidia/nemotron-3.5-super-vl:free",

    messages= [
        {
            "role" : "user",
            "content" : prompt
        }
    ]

)

ai_reply = response.choices[0].message.content
print("[AI] :", ai_reply)