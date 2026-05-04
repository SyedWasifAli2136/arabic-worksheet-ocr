import base64
import json
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def ask_gpt_vision_for_json(image_path):
    base64_image = encode_image(image_path)

    prompt = """
You are an AI that reads educational worksheets in Arabic and creates structured JSON dynamically based on what you see.

Please extract as much structured information as possible, such as:
- Title, subject, institute (if visible)
- Grade, term, page number (if visible)
- Questions (any number, any type: MCQs, blanks, matching, math)
- Math expressions as LaTeX or plain text
- Support Arabic symbols and formatting
- Use Arabic keys for questions like "س1", "س2", etc.

Return JSON in this structure (flexible in length and content):
{
  "title": "",
  "subject": "",
  "institute": "",
  "grade": "",
  "term": "",
  "page_number": "",
  "questions": {
    "س1": "question content or object",
    "س2": {
      "type": "matching",
      "pairs": [
        {"left": "كلمة", "right": "Meaning"}
      ]
    },
    "س3": {
      "type": "math",
      "expression": "5x + 2 = 12"
    }
  }
}

Only return valid JSON. No extra text, explanation, or markdown.
"""

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/png;base64,{base64_image}"
                        }
                    }
                ]
            }
        ],
        max_tokens=2000
    )

    return response.choices[0].message.content

# -------- MAIN PROGRAM --------
if __name__ == "__main__":
    image_path = input("Enter image path (e.g. worksheet.png): ").strip()

    if not os.path.exists(image_path):
        print(f"Error: File not found — {image_path}")
        exit(1)

    print(f"Processing: {image_path}...")
    json_result = ask_gpt_vision_for_json(image_path)

    output_file = os.path.splitext(image_path)[0] + "_output.json"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(json_result)

    print(f"JSON saved to {output_file}")
