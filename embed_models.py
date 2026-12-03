from ai_helper import client

for m in client.models.list():
    if "embedContent" in (m.supported_actions or []):
        print(m.name)