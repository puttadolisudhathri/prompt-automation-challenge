
from task1_ecommerce.ecommerce_automation import analyze_ecommerce_task
from task2_medical.medical_automation import analyze_medical_task
from task3_quantum_comparison.quantum_comparison import generate_comparison


def display_menu():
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
    print("\n--- E-COMMERCE AUTOMATION ---")

    task = input(
        "Enter an e-commerce task: "
    ).strip()

    if not task:
        print("Error: Task description cannot be empty.")
        return

    analyze_ecommerce_task(task)


def run_medical():
    print("\n--- MEDICAL AUTOMATION ---")

    task = input(
        "Enter a medical automation task: "
    ).strip()

    if not task:
        print("Error: Task description cannot be empty.")
        return

    analyze_medical_task(task)


def run_quantum_comparison():
    print("\n--- AI VS QUANTUM COMPUTING ---")

    generate_comparison()


def main():
    print("\nWelcome to AI-Based Prompt Automation!")
    print("Powered by Gemini LLM and LangChain.")

    while True:
        display_menu()

        choice = input(
            "\nEnter your choice (1-4): "
        ).strip()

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
            print(f"\nUnexpected error: {error}")
            print("Please try again.")

        input("\nPress Enter to return to the main menu...")


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\nApplication stopped.")
