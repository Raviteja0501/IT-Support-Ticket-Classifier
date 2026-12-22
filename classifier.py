import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

VALID = {"High", "Medium", "Low"}

SYSTEM_PROMPT = """You are a helpful, highly skilled assistant for classifying IT support
tickets into High, Medium and Low priority based on the given criteria.

Criteria for High priority: The issue is reoccurring and many users are facing the same problem,
OR the user mentions any deadline, OR the user uses words that indicate urgency (ASAP, urgent, immediately).

Criteria for Medium priority: The issue is not reoccurring. The problem is unique to one user
and affects their work, but there is no deadline or urgency.

Criteria for Low priority: The issue is not reoccurring and has no impact on work or urgency
(for example a cosmetic issue or a general question).

Do not give any explanation. Just classify the ticket into one of the above categories.
Reply with exactly one word: High, Medium or Low."""


def get_completion(ticket, model=MODEL):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": ticket},
    ]
    try:
        response = client.chat.completions.create(
            model=model, messages=messages, temperature=0
        )
        result = response.choices[0].message.content.strip().strip(".")
        result = result.capitalize()
        if result not in VALID:
            print(f"Unexpected model output: {result!r}")
            return None
        return result
    except Exception as e:
        print(f"API call failed: {e}")
        return None


if __name__ == "__main__":
    tickets = [
        "My VPN is not working and I need to access the internal resources ASAP.",
        "Many of us on the finance floor cannot open the shared drive since morning.",
        "My Outlook signature is not showing my new designation.",
        "Laptop screen flickers sometimes when I move the lid.",
    ]
    for ticket in tickets:
        print(f"Ticket: {ticket}")
        print(f"Priority: {get_completion(ticket)}")
        print("-" * 40)