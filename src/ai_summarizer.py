import os
from groq import Groq
from dotenv import load_dotenv
from src.parser import LogEntry

#konstr laduje klucz z .env i tworzy client groq
class AISummarizer:
    def __init__(self):
        load_dotenv()
        api_key = os.environ.get("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        self.client = Groq(api_key=api_key)

    def summarize(self, problem_entries: list[LogEntry],
                  error_count: int, error_rate: float) -> str:
        logs_text = "\n".join(
            f"{e.timestamp} [{e.level}] {e.service} - {e.message}"
            for e in problem_entries
        )
        #ai prompt, wklejam logi, podaje staty
        prompt = f"""You are a DevOps engineer analyzing logs from a financial transaction system.

        Here are {len(problem_entries)} sample problematic log entries (errors and warnings):

        {logs_text}

        Overall statistics:
        - Total errors: {error_count}
        - Error rate: {error_rate:.2%}

        Please provide:
        1. A brief summary of the main issues (2-3 sentences)
        2. The most critical problem and its potential root cause
        3. Recommended actions for the DevOps team (3-5 bullet points)

        Be concise and actionable."""

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a senior DevOps engineer specializing in financial systems."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=500,
        )

        return response.choices[0].message.content


