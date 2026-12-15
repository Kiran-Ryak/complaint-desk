import json
import os

from dotenv import load_dotenv
from openai import AsyncOpenAI
from pydantic import ValidationError

from desk.models import Triage

### E-energy C-chip [I-infra M-model A-application] -----5 layers of AI


SYSTEM=(
    "You triage customer complaints for setu bank.\n" 
    "Reply with Json only with the following keys:\n"
    ' "category": one of "Card", "Loan", "Account", "Digital"\n'
    ' "urgency": one of "low", "medium", "high"\n'
    ' "reason": a short reason explaining your choice\n'
    "Card: debit or credit card related issues, ATM issues, PIN, card transactions.\n"
    "Loan: loans,EMIs,loan interest,loan applications.\n"
    "Account: savings, current, fixed deposits, and other account-related issues.\n"
    "Digital: mobile banking, net banking, UPI, and other digital banking issues.\n"
    "high:money lost, card stolen, account hacked, fraud, or any other urgent issue.\n"
    "medium: issues that need to be resolved within 24 hours, but not urgent.\n"
    "low: issues that can be resolved within a few days, not urgent.question or request for information\n"
)

def make_client():
    load_dotenv(override=True)
    client = AsyncOpenAI(
        base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"),max_retries=3
    )
    return client,os.getenv("MODEL")

async def classify(client, model, text):
   messages=[
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": text},]
   reply = await client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.0,
        response_format={"type": "json_object"},
    )
   usage={
       "prompt_tokens": reply.usage.prompt_tokens,
       "completion_tokens": reply.usage.completion_tokens,
       
   }

   raw=reply.choices[0].message.content
   try:
       return Triage(**json.loads(raw)),usage
   except (json.JSONDecodeError, ValidationError, TypeError) :
       return None,usage