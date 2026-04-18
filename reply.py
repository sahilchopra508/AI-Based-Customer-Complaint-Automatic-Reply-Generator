import requests

OPENROUTER_API_KEY = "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"   
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

def generate_reply(complaint, labels, website_under_maintainence=False):
    """
    Generate a customer support reply using DeepSeek (OpenRouter).
    """
    
    prompt = f"""
    Complaint: "{complaint}"
    Labels: {labels}
    Please generate a short, final customer care reply (under 15 words, no contact info).
    """
    payload = {
        "model": "meta-llama/llama-3.3-70b-instruct:free",  # Llama 3.3 70B Instruct free model
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost", 
        "X-Title": "MP Complaint Assistant",  
    }

    response = requests.post(OPENROUTER_URL, headers=headers, json=payload)

    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"].strip()
    else:
        print(f"Error: {response.status_code}, {response.text}")
        return "Thanks for your message. We are looking into this and will help soon."
