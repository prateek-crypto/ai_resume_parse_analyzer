import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY nahi hai bhai. Check your .env file.")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"

def llm_ans(prompt):
    message = {
        "role": "user",
        "content": prompt
    }
    messages =[message]
    response = client.chat.completions.create(
        model=model,
        messages=messages)
    answer = response.choices[0].message.content    
    return answer


bad_prompt ="""
#ROLE:
you are support assisstant for mobile/laptop company.
#TASK:
you have to classify the issue in a category
This is a user complaint :
#CONSTRAINT:
you have to classify the issue in one of the three categories namely billing,technical and return.
#OUTPUT FORMAT:
you have to give answer in one word only. The one word should be one of the three categories mentioned above in constraints.
#EXAMPLE:
for instance if he wants refund then categroy will be return.
#FALLBACK:
if the answer is unrelated to the categroies mentioned in the constraints,then the answer should be OTHER.
My laptop is not working.
"""
print(llm_ans(bad_prompt))