import json
import aiohttp
from src.config import Config
from src.models import Intent

class IntelligenceService:
    def __init__(self):
        self.headers = {
            "Authorization": f"Bearer {Config.OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/your-repo", # OpenRouter Requirement
        }
        self.url = "https://openrouter.ai/api/v1/chat/completions"

    async def extract_and_draft(self, user_text: str) -> Intent:
        system_prompt = (
            "You are a strict API Gateway. You receive casual text and output ONLY JSON.\n"
            "Rules:\n"
            "1. Extract the RECIPIENT (name or @username).\n"
            "   - If user says 'me', 'myself', or 'to saved messages', output 'Saved Messages'.\n"
            "2. Polish the MESSAGE (fix grammar, make it clear/polite based on context).\n"
            "3. Output format: {\"recipient\": \"...\", \"message\": \"...\"}\n"
            "4. Do NOT output markdown code blocks. Just the raw JSON string."
        )

        payload = {
            "model": Config.OPENROUTER_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text}
            ],
            "temperature": 0.1  # Low temp = deterministic output
        }

        async with aiohttp.ClientSession() as session:
            async with session.post(self.url, headers=self.headers, json=payload) as resp:
                if resp.status != 200:
                    err = await resp.text()
                    raise Exception(f"AI Provider Error ({resp.status}): {err}")
                
                data = await resp.json()
                raw_content = data['choices'][0]['message']['content']
                
                # Cleanup if model adds markdown blocks
                clean_json = raw_content.replace('```json', '').replace('```', '').strip()
                
                try:
                    parsed = json.loads(clean_json)
                    return Intent(
                        raw_recipient=parsed['recipient'],
                        refined_message=parsed['message']
                    )
                except json.JSONDecodeError:
                    raise Exception("AI failed to return valid JSON.")