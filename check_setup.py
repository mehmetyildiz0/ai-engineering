# Run this to check everything works:  python check_setup.py
import os, pandas, fitz, anthropic

print("Python libraries OK: pandas", pandas.__version__, "| anthropic", anthropic.__version__)

# read the key from .env
for line in open(".env"):
    if line.startswith("ANTHROPIC_API_KEY="):
        os.environ["ANTHROPIC_API_KEY"] = line.split("=", 1)[1].strip()

if not os.environ.get("ANTHROPIC_API_KEY"):
    print("No API key yet: paste it into .env")
else:
    client = anthropic.Anthropic()
    reply = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=50,
        messages=[{"role": "user", "content": "Say hello to Mehmet in one short sentence."}],
    )
    print("API OK:", reply.content[0].text)