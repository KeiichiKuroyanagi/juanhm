import os
import json
from typing import List, Dict
from pydantic import BaseModel
from openai import OpenAI

# Initialize OpenAI Client (ensure OPENAI_API_KEY is in your environment)
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", "your-key-here"))

class DocumentInsight(BaseModel):
    summary: str
    key_entities: List[str]
    sentiment: str
    confidence_score: float

class JuanHMEngine:
    def __init__(self, model: str = "gpt-4o"):
        self.model = model

    def analyze_document_text(self, text: str) -> DocumentInsight:
        """
        Processes document text to extract structured insights.
        """
        prompt = (
            "Analyze the following document text. Provide a concise summary, "
            "list the key entities (names, organizations, dates), detect the sentiment, "
            "and provide a confidence score (0-1).\n\n"
            f"Document Text:\n{text}"
        )

        response = client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )

        result = json.loads(response.choices[0].message.content)
        return DocumentInsight(**result)

if __name__ == "__main__":
    # Example usage with dummy text
    engine = JuanHMEngine()
    sample_text = (
        "On October 12, 2023, GlobalTech Solutions acquired NextGen AI for  million. "
        "The acquisition aims to strengthen GlobalTech's position in the cloud infrastructure market."
    )
    
    print("🔍 JuanHM: Processing Document Intelligence...")
    insights = engine.analyze_document_text(sample_text)
    print(f"Summary: {insights.summary}")
    print(f"Entities: {', '.join(insights.key_entities)}")
    print(f"Confidence: {insights.confidence_score}")