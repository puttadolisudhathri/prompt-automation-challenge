
import logging
from pathlib import Path

# Create a logs folder in the main project directory.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Save detailed errors for debugging.
logging.basicConfig(
    filename=LOG_DIR / "app.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def handle_api_error(error, module_name):
    error_name = type(error).__name__
    error_text = str(error).lower()

    # Record the complete error details in the log file.
    logging.exception(
        "%s failed. Error type: %s",
        module_name,
        error_name
    )

    print(f"\n{module_name} Error:")

    if error_name == "ResourceExhausted" or "quota" in error_text:
        print("Gemini API quota or rate limit exceeded.")
        print("Check your API usage and try again later.")

    elif error_name in ("PermissionDenied", "Unauthenticated"):
        print("Gemini authentication failed.")
        print("Check your API key and permissions.")

    elif error_name == "NotFound":
        print("Requested Gemini model was not found.")

    elif error_name in ("ServiceUnavailable", "InternalServerError"):
        print("Gemini service is temporarily unavailable.")

    elif error_name in ("DeadlineExceeded", "TimeoutError"):
        print("The Gemini request timed out.")

    elif "api key" in error_text or "api_key" in error_text:
        print("API key configuration problem. Check your .env file.")

    else:
        print("An unexpected error occurred.")
        print(f"Technical error: {error_name}")
        print("See logs/app.log for debugging details.")
