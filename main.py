
import os
from typing import Literal

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field, ValidationError

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

# Connect to Gemini
client = genai.Client(api_key=api_key)


# Define the required JSON schema
class FeedbackResult(BaseModel):
    positive_points: list[str] = Field(
        description="Positive points in the feedback"
    )
    negative_points: list[str] = Field(
        description="Negative points in the feedback"
    )
    overall_sentiment: Literal["Positive", "Negative", "Neutral"]
    main_problem: str
    suggested_improvement: str


# Generate and validate structured JSON
def analyze_feedback(feedback: str, max_attempts: int = 3):

    prompt = f"""
    Analyse this student feedback carefully:
    {feedback}

    Identify positive points, negative points, overall sentiment,
    main problem and one practical improvement.
    Do not make assumptions beyond the feedback.
    """

    for attempt in range(1, max_attempts + 1):
        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=FeedbackResult,
                ),
            )

            # Validate JSON using Pydantic
            result = FeedbackResult.model_validate_json(response.text)

            print("\nVALID JSON OUTPUT")
            print(result.model_dump_json(indent=2))

            return result

        except (ValidationError, ValueError) as error:
            print(f"Attempt {attempt} failed: {error}")

            if attempt == max_attempts:
                raise RuntimeError(
                    "Could not generate valid JSON after retries"
                ) from error

            prompt += (
                "\nYour previous response failed validation. "
                "Correct the response and try again. "
                f"Validation error: {error}"
            )

    raise RuntimeError("Analysis failed")


# Test the project
if __name__ == "__main__":
    student_feedback = (
        "The library is not clean and computers are not working properly."
)

    analyze_feedback(student_feedback)
