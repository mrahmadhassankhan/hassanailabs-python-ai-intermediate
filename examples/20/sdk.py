from google import genai
from google.genai import types

from settings import BASE_URL, KEY, MODEL

client = genai.Client(api_key=KEY, http_options=types.HttpOptions(base_url=BASE_URL))   # pip install google-genai
reply = client.models.generate_content(
    model=MODEL,
    contents="What does an SDK do?",
    config=types.GenerateContentConfig(system_instruction="Answer in one sentence.", temperature=0.2),
)
print(reply.text)
print(reply.usage_metadata.total_token_count, "tokens")
