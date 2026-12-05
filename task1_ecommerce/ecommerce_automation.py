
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


def create_gemini_chain():
    """Create a LangChain chain connected to Gemini."""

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
            You are an AI automation and risk assessment expert.

            Analyze e-commerce tasks with MEDIUM criticality.

            Include:
            1. Introduction
            2. Tasks AI can automate
            3. Advantages
            4. Disadvantages
            5. Possible risks
            6. Risk mitigation strategies
            7. Human supervision requirements
            8. Final recommendation

            Safety rules:
            - Never claim AI is 100% accurate.
            - Do not authorize real payments or refunds.
            - Require human approval for disputed orders,
              high-value refunds and suspicious transactions.
            - Protect customer personal information.
            - Identify decisions requiring human review.

            Use clear headings and practical examples.
            """
        ),
        (
            "human",
            "Analyze the following e-commerce task: {task}"
        )
    ])

    # Connect prompt, Gemini model and text output parser.
    return prompt | llm | StrOutputParser()


def analyze_ecommerce_task(task_description):
    """Analyze an e-commerce task using Gemini."""

    if not isinstance(task_description, str) or not task_description.strip():
        print("Please enter a valid task description.")
        return

    try:
        chain = create_gemini_chain()

        print("\nAnalyzing your e-commerce task...")
        print("Please wait...\n")

        result = chain.invoke({
            "task": task_description.strip()
        })

        if not result or not result.strip():
            raise ValueError("Gemini returned an empty response.")

        print("=" * 60)
        print("       E-COMMERCE AUTOMATION ANALYSIS")
        print("=" * 60)
        print(result)
        print("=" * 60)

    except Exception as error:
        handle_api_error(error, "E-commerce Automation")


def main():
    print("\n" + "=" * 45)
    print("     TASK 1: E-COMMERCE AUTOMATION")
    print("=" * 45)

    print("\nExample tasks:")
    print("1. Order tracking")
    print("2. Return request processing")
    print("3. Inventory management")
    print("4. Customer support")

    task = input("\nEnter an e-commerce task to analyze: ")

    analyze_ecommerce_task(task)


if __name__ == "__main__":
    main()
