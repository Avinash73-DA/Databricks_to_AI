import requests

class LLM():
    def __init__(self,gemini_key):
        self.gemini_key = gemini_key
    
    def gemini_2_flash(self,Prompt):
        gemini_url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

        g_header = {
            'Content-Type': 'application/json',
            'X-goog-api-key': f'{self.gemini_key}'
        }

        data = {
            "contents": [
            {
                "parts": [
                {
                    "text": f"{Prompt}"
                }
                ]
            }
            ]
        }

        try:
            response = requests.post(gemini_url, headers=g_header, json=data, timeout=30)

            if response.status_code == 200:
                resp_json = response.json()
                text = (
                    resp_json.get("candidates", [{}])[0]
                    .get("content", {})
                    .get("parts", [{}])[0]
                    .get("text")
                )
                
                return text
            else:
                print(f"{response.status_code} --> {response.content}")

        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")