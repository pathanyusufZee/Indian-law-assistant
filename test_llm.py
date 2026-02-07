from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:8080/v1",
    api_key="local"  # dummy, required but unused
)

response = client.chat.completions.create(
    model="qwen1_5-1_8b-chat-q5_k_m.gguf",
    messages=[
        {"role": "system", "content": "You are a legal assistant."},
        {"role": "user", "content": "Explain IPC section 420 in simple words."}
    ],
    max_tokens=200
)

print(response.choices[0].message.content)