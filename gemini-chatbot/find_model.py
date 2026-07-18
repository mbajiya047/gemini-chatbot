import urllib.request
import json

API_KEY = "AQ.Ab8RN6LXqLG3UJoNKD5fC1slmk-r8kCAR8yzvpjSiwL3o7dBWg"
url = f"https://generativelanguage.googleapis.com/v1beta/models?key={API_KEY}"

models = []
page_token = ""

while True:
    req_url = url
    if page_token:
        req_url += f"&pageToken={page_token}"
    
    try:
        response = urllib.request.urlopen(req_url)
        data = json.loads(response.read().decode())
        if 'models' in data:
            models.extend(data['models'])
        
        page_token = data.get('nextPageToken')
        if not page_token:
            break
    except Exception as e:
        print(f"Error: {e}")
        break

valid_models = []
for m in models:
    name = m.get('name', '')
    methods = m.get('supportedGenerationMethods', [])
    if 'generateContent' in methods:
        if 'embedding' not in name and 'aqa' not in name and 'imagen' not in name and 'veo' not in name:
            valid_models.append(name)

print("Available text generation models for this key:")
for vm in valid_models:
    print(vm)
