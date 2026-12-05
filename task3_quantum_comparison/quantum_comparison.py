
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


def create_comparison_chain():
    """Create a LangChain chain for AI and quantum comparison."""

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
            You are an expert in Artificial Intelligence
            and Quantum Computing.

            Prepare a detailed comparison of AI and Quantum Computing.

            Include these sections:

            1. Introduction to AI
            2. Introduction to Quantum Computing
            3. Five comparison points:
               - Working principle
               - Speed and performance
               - Accuracy and reliability
               - Applications
               - Risks and limitations

            4. LOW-CRITICALITY TASKS
               Explain how AI and quantum computing can be used.

            5. MEDIUM-CRITICALITY TASKS
               Explain suitable applications and limitations.

            6. HIGH-CRITICALITY TASKS
               Explain medical, financial and safety-related
               applications and the need for human supervision.

            7. Advantages of AI
            8. Advantages of Quantum Computing
            9. Current limitations of Quantum Computing
            10. Future possibilities
            11. Final recommendation

            IMPORTANT FACTS:

            - AI and quantum computing are different technologies.
            - AI can already automate many practical digital tasks.
            - Quantum computing uses quantum-mechanical principles.
            - Current quantum computers have hardware limitations,
              noise and error-correction challenges.
            - Quantum computing is not a universal replacement
              for classical computers or AI.
            - Do not claim that quantum computers currently
              perform all tasks faster than classical computers.
            - High-criticality decisions require appropriate
              human supervision regardless of technology.

            Use five clear comparison points and practical examples.
            """
        ),
        (
            "human",
            """
            Compare AI and Quantum Computing for low,
            medium and high-criticality task automation.

            Provide examples and a detailed report.
            """
        )
    ])

    # Connect prompt, Gemini model and text output parser.
    return prompt | llm | StrOutputParser()


def generate_comparison():
    """Generate the AI versus Quantum Computing report."""

    try:
        chain = create_comparison_chain()

        print("\nGenerating comparison report...")
        print("Please wait...\n")

        result = chain.invoke({})

        if not result or not result.strip():
            raise ValueError("Gemini returned an empty response.")

        print("=" * 65)
        print("       AI VS QUANTUM COMPUTING REPORT")
        print("=" * 65)
        print(result)
        print("=" * 65)

    except Exception as error:
        handle_api_error(error, "Quantum Comparison")


def main():
    print("\n" + "=" * 50)
    print("     TASK 3: AI VS QUANTUM COMPUTING")
    print("=" * 50)

    generate_comparison()


if __name__ == "__main__":
    main()
