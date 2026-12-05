
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from utils.error_handler import handle_api_error


# Load the API key from the main project folder.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

API_KEY = os.getenv("GOOGLE_API_KEY")


def create_medical_chain():
    """Create a LangChain chain for medical risk assessment."""

    if not API_KEY:
        raise ValueError(
            "GOOGLE_API_KEY is missing. Check your .env file."
        )

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=API_KEY,
        temperature=0.3,
        max_retries=1,
        timeout=60
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are an AI safety and medical automation risk analyst.

            Analyze the use of AI in HIGH-CRITICALITY medical tasks.

            Structure your report using these sections:

            1. Introduction
            2. Medical tasks AI can assist with
            3. Advantages of AI automation
            4. Disadvantages of AI automation
            5. Possible risks
            6. Risk mitigation strategies
            7. Mandatory human supervision
            8. Final recommendation

            SAFETY REQUIREMENTS:

            - AI must not independently diagnose patients.
            - AI must not prescribe or change medications.
            - AI must not independently decide treatments.
            - Doctors must verify medical information.
            - Patient privacy and confidentiality must be protected.
            - Emergency cases must be escalated to qualified
              medical professionals immediately.
            - AI-generated summaries must be checked against
              original medical records.
            - Never claim that AI is 100% accurate.

            Distinguish between administrative assistance,
            clinical decision support, and autonomous medical decisions.

            Use practical examples and clear headings.
            """
        ),
        (
            "human",
            "Analyze this medical automation scenario: {task}"
        )
    ])

    # Connect the prompt, Gemini model and text output parser.
    return prompt | llm | StrOutputParser()


def analyze_medical_task(task_description):
    """Generate a medical automation risk assessment."""

    if not isinstance(task_description, str) or not task_description.strip():
        print("Please enter a valid medical task.")
        return

    try:
        chain = create_medical_chain()

        print("\nAnalyzing medical automation...")
        print("Please wait...\n")

        result = chain.invoke({
            "task": task_description.strip()
        })

        if not result or not result.strip():
            raise ValueError("Gemini returned an empty response.")

        print("=" * 60)
        print("       MEDICAL AUTOMATION RISK REPORT")
        print("=" * 60)
        print(result)
        print("=" * 60)

    except Exception as error:
        handle_api_error(error, "Medical Automation")


def main():
    print("\n" + "=" * 45)
    print("       TASK 2: MEDICAL AUTOMATION")
    print("=" * 45)

    print("\nExample medical tasks:")
    print("1. Medical report summarization")
    print("2. Appointment scheduling")
    print("3. Patient record management")
    print("4. Diagnosis support")

    task = input("\nEnter a medical automation task: ")

    analyze_medical_task(task)


if __name__ == "__main__":
    main()
