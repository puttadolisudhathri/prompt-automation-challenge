
from task1_ecommerce.ecommerce_automation import analyze_ecommerce_task
from task2_medical.medical_automation import analyze_medical_task
from task3_quantum_comparison.quantum_comparison import generate_comparison

from utils.error_handler import handle_api_error


def display_menu():
    """Display the available automation tasks."""

    print("\n" + "=" * 55)
    print("       AI PROMPT AUTOMATION PROJECT")
    print("=" * 55)

    print("\nChoose an automation task:")
    print("1. E-commerce Automation")
    print("   Criticality: MEDIUM")

    print("\n2. Medical Automation")
    print("   Criticality: HIGH")

    print("\n3. AI vs Quantum Computing Comparison")
    print("   Criticality: LOW / MEDIUM / HIGH")

    print("\n4. Exit")
    print("=" * 55)


def run_ecommerce():
    """Collect input and execute e-commerce automation."""

    print("\n--- E-COMMERCE AUTOMATION ---")

    task = input("Enter an e-commerce task: ").strip()

    if not task:
        print("Error: Task description cannot be empty.")
        return

    analyze_ecommerce_task(task)


def run_medical():
    """Collect input and execute medical automation."""

    print("\n--- MEDICAL AUTOMATION ---")

    task = input("Enter a medical automation task: ").strip()

    if not task:
        print("Error: Task description cannot be empty.")
        return

    analyze_medical_task(task)


def run_quantum_comparison():
    """Execute the AI versus Quantum Computing comparison."""

    print("\n--- AI VS QUANTUM COMPUTING ---")

    generate_comparison()


def main():
    """Run the main application menu."""

    print("\nWelcome to AI-Based Prompt Automation!")
    print("Powered by Gemini LLM and LangChain.")

    while True:
        display_menu()

        # Get the user's menu selection.
        try:
            choice = input("\nEnter your choice (1-4): ").strip()

        except KeyboardInterrupt:
            print("\n\nApplication stopped by user.")
            break

        # Execute the selected automation module.
        try:
            if choice == "1":
                run_ecommerce()

            elif choice == "2":
                run_medical()

            elif choice == "3":
                run_quantum_comparison()

            elif choice == "4":
                print("\nThank you for using the application!")
                print("Exiting successfully.")
                break

            else:
                print(
                    "\nInvalid choice! "
                    "Please select 1, 2, 3 or 4."
                )

        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")

        except Exception as error:
            # Log unexpected errors using the shared error handler.
            handle_api_error(error, "Main Application")

        # Return to the main menu after task execution.
        try:
            input("\nPress Enter to return to the main menu...")

        except KeyboardInterrupt:
            print("\nReturning to the main menu...")


if __name__ == "__main__":
    try:
        main()

    except Exception as error:
        handle_api_error(error, "Application Startup")
