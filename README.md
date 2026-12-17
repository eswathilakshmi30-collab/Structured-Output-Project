# Structured Output Project

## Project Description
This project uses Google Gemini AI to analyse student feedback and generate structured JSON output.

## Technologies Used
- Python
- Google Gemini API
- Pydantic
- Python-dotenv

## Features
- Generates structured JSON.
- Uses Pydantic for schema validation.
- Validates AI-generated responses.
- Includes retry handling.
- Analyses positive and negative student feedback.

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

5. Run the project:

```bash
python main.py
```

## Output
The project generates validated JSON containing:
- Positive points
- Negative points
- Overall sentiment
- Main problem
- Suggested improvement