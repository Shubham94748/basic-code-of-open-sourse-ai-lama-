from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

while(True):
  shubham = input("ask any question = ")

  client = Groq(api_key=os.getenv("GROQ_API_KEY"))
  response = client.chat.completions.create(model="llama-3.1-8b-instant",
  messages=[
    {"role":"user","content": shubham}
    ]
  )

  print(response.choices[0].message.content)
