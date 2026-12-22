# from openai import OpenAI
# from dotenv import load_dotenv
# import os

# #Prompt_Engineering

# load_dotenv()
# agent = OpenAI(
    
#     base_url = "https://openrouter.ai/api/v1",
#     api_key = os.getenv("SHIVAM_API_KEY")
# )

# # prompt = input("[You] : ")
# prompt = None


# # ---------------- Role or Persona Prompting ----------------
# messages = [
#     {
#         "role" : "system",

#         # "content" : "You are a IT trainer who teaches to students of Computer Engineering from different colleges in a private computer coaching academy at Ahmedabad"

#         "content" : "You are grade-5 teacher in a school at Ahmedabad who teaches AI to young kids"
#     },
#     {
#         "role" : "user",

#         "content" : prompt
#     }
# ]

# # ---------------- Prompting Techniques : A few shot prompting ----------------

# # One shot prompting
# messages = [
#     {
#         "role" : "user",
#         "content" : "The party was fun"
#     },
#     {
#         "role" : "assistant",
#         "content" : "Positive."
#     },
#     {
#         "role" : "user",
#         "content" : "I really admire the efforts you are taking selflessly"
#     }
# ]

# # Three shot prompting
# messages = [
#     {
#         "role" : "user",
#         "content" : "The party was fun"
#     },
#     {
#         "role" : "assistant",
#         "content" : "Positive."
#     },
#     {
#         "role" : "user",
#         "content" : "The food was terrible"
#     },
#     {
#         "role" : "assistant",
#         "content" : "Negative."
#     },
#     {
#         "role" : "user",
#         "content" : "You aproach towards this problem is not that great but it is always good to do something rather than doing nothing."
#     },
#     {
#         "role" : "assistant",
#         "content" : "Neutral."
#     },
#     {
#         "role" : "user",
#         # "content" : "I really admire the efforts you are taking selflessly"
#         # "content" : "You are a poor joke."
#         "content" : "Well tried, but this could have been done in a better way."
#     }
# ]

# # zero shot prompting
# messages = [
#     {
#         "role" : "system",
#         "content" : "You are a sentiment analyst AI, your job is to classify the prompt given by user into positive/negative or neutral sentiment"
#     },
#     {
#         "role" : "user",
#         "content" : "The party was fun"
#     }
# ]

# # ---------------- Generating Structured Output ----------------
# messages = [
#     {
#         "role" : "user",

#         "content" : """
#         Give me output in json format:

#         name
#         age
#         gender

#         Student: Urmi, 20, Female
#         """
#     }
# ]

# # ---------------- Conversation Memory/Multi-turn Conversation ----------------
# messages = [
#     {
#         "role" : "user",

#         "content" : "Good Morning!"
#     }, 
#     {
#         "role" : "assistant",

#         "content" : "Good morning Rushi, how may I help you today?"
#     },
#     {
#         "role" : "user",

#         "content" : "I want you to write my introduction as a third party. I am a student of computer engineering in Royal Technosoft Oracle University studying in sem 6. I do a lot of charity in different NGOs, I am also hardworking, usually a ranker in the college. I also took part in an inter-college cricket tournament once. I have also represented my college in a GDG event."
#     }
# ]



# messages = [
#     {
#         "role" : "system", 

#         "content" : "You are a writer who is known for writing un-common, out of the box articles"
#     },
#     {
#         "role" : "user",

#         "content" : "Write approx a 100 word article that starts with - On one evening when I was relaxing on the a river bank, all of a sudden I saw a ..."
#     }
# ]



# # ---------------- Parameter: Max Tokens/ Max Completion Tokens ----------------
# response = agent.chat.completions.create(

#     model= "openrouter/free",

#     messages= messages,

#     temperature= 1.0,

#     # max_tokens= 100
#     max_completion_tokens= 100
# )

# # print(f"Response :\n{response}")
# print("Model Called:", response.model)
# print("Provider:", response.model)
# print("Tokens Used:", response.usage.total_tokens)

# ai_reply = response.choices[0].message.content
# print("[AI] :", ai_reply)



from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

agent = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("SHIVAM_API_KEY")
)

messages = [
    {
        "role": "system",
        "content": "You are a creative article writer."
    },
    {
        "role": "user",
        "content": """
        Write approximately a 100 word article that starts with:
        On one evening when I was relaxing on a river bank,
        all of a sudden I saw a...
        """
    }
]

response = agent.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    temperature=1.0,
    max_tokens=2048
)

print("Model Called:", response.model)
print("Provider:", getattr(response, "provider", "Unknown"))
print("Tokens Used:", response.usage.total_tokens)
print("Finish Reason:", response.choices[0].finish_reason)

ai_reply = response.choices[0].message.content

if ai_reply:
    print("[AI]:", ai_reply)
else:
    print("[AI]: No response generated. Try again.")
