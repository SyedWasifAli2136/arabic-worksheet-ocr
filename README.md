# Arabic Worksheet OCR

A GPT-4o Vision-powered tool that reads **Arabic educational worksheet images** and extracts fully structured JSON — supporting fill-in-the-blank, MCQ, true/false, matching, and math question types with Arabic formatting.

---

## Features

- **GPT-4o Vision** — Sends worksheet images directly to GPT-4o for intelligent extraction
- **Dynamic JSON Output** — Adapts to any worksheet structure — no fixed schema required
- **Arabic Support** — Handles Arabic text, RTL formatting, and Arabic question numbering (`س1`, `س2`, etc.)
- **Multi Question Type Support** — MCQ, fill-in-the-blank, true/false, matching, math (LaTeX)
- **Metadata Extraction** — Pulls title, subject, institute, grade, term, page number when visible
- **Secure Config** — API key loaded from `.env`, never hardcoded

---

## Tech Stack

| Layer | Technology |
|---|---|
| Vision AI | OpenAI GPT-4o |
| Image Encoding | Python base64 |
| Config | python-dotenv |
| Output | JSON (UTF-8 encoded) |

---

## Project Structure

```
arabic-worksheet-ocr/
│
├── ocr.py                              # Main script — encode image + call GPT-4o + save JSON
│
├── sample_outputs/
│   ├── sample_islamic_education.json   # Sample output: Islamic Education worksheet (Grade 1)
│   └── sample_math.json                # Sample output: Math worksheet
│
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/SyedWasifAli2136/arabic-worksheet-ocr.git
cd arabic-worksheet-ocr
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set your OpenAI API key

```bash
cp .env.example .env
# Fill in your OpenAI API key in .env
```

### 5. Run

```bash
python ocr.py
# Enter your worksheet image path when prompted e.g. worksheet.png
```

Output is saved as `{image_name}_output.json` in the same directory.

---

## Supported Question Types

| Type | JSON key | Description |
|---|---|---|
| Fill in the blank | `fill-in-the-blanks` | Sentences with blanks |
| Multiple choice | `mcq` | Options in parentheses |
| True / False | `true-false` | Statements with ✔/✘ |
| Matching | `matching` | Left-right pairs |
| Math | `math` | Expressions in LaTeX or plain text |

---

## Sample Output

**Islamic Education Worksheet (Grade 1):**
```json
{
  "title": "الوضوء",
  "subject": "التربية الإسلامية",
  "institute": "معهد اللغة المشرق الأزهري",
  "grade": "الصف الأول الابتدائي",
  "page_number": "19",
  "questions": {
    "س1": {
      "type": "fill-in-the-blanks",
      "content": ["١- الله يحب المسلم .......... التنظيف."]
    },
    "س2": {
      "type": "mcq",
      "content": ["١- المسلم يتوضأ بماء .......... (غير طاهر - طاهر)"]
    }
  }
}
```

Full sample outputs are available in the `sample_outputs/` folder.

---

## How It Works

```
Worksheet Image (.png / .jpg)
        │
        ▼
base64 encode image
        │
        ▼
GPT-4o Vision API
  (structured Arabic extraction prompt)
        │
        ▼
Raw JSON string response
        │
        ▼
Save as {filename}_output.json (UTF-8)
```

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

*Built by [Syed Wasif Ali](https://github.com/SyedWasifAli2136) · AI Engineer*
