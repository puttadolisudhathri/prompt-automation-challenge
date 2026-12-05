# AI-Based Prompt Automation and Risk Assessment Using Gemini LLM

## 1. Project Overview

This project demonstrates AI-powered task automation and risk assessment using Google's Gemini Large Language Model (LLM) integrated with LangChain.

The application analyzes tasks from different domains, generates detailed reports, and identifies potential risks, benefits, limitations, and safety measures.

It contains three independent modules:

1. E-commerce Automation
2. Medical Automation
3. AI vs Quantum Computing Comparison

## 2. Project Objectives

- Explore AI-powered automation using Gemini LLM.
- Generate structured reports from user-provided tasks.
- Identify risks and limitations of automation.
- Improve reliability through input validation and error handling.
- Demonstrate responsible and safe use of AI.

## 3. Technologies Used

- Python
- Google Gemini LLM
- LangChain
- LangChain Google GenAI
- Python Dotenv
- Pydantic

## 4. Project Structure

```text
prompt-automation-challenge/
│
├── task1_ecommerce/
│   └── ecommerce_automation.py
│
├── task2_medical/
│   └── medical_automation.py
│
├── task3_quantum_comparison/
│   └── quantum_comparison.py
│
├── utils/
│   ├── __init__.py
│   └── error_handler.py
│
├── main.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## 5. Project Modules

### Module 1: E-commerce Automation

Analyzes e-commerce tasks such as:

- Order tracking
- Return request processing
- Customer support automation
- Product-related queries

The module evaluates automation benefits, risks, limitations, and human supervision requirements.

### Module 2: Medical Automation

Analyzes medical automation tasks such as:

- Medical report summarization
- Appointment scheduling
- Patient record management
- Diagnosis support workflows

**Safety considerations:**
- AI must not independently diagnose patients.
- AI must not prescribe or change medications.
- Doctors must verify AI-generated information.
- Patient privacy and data security must be protected.

### Module 3: AI vs Quantum Computing Comparison

Compares Artificial Intelligence and Quantum Computing across:

- Working principles
- Speed and performance
- Accuracy and reliability
- Real-world applications
- Risks and limitations

The comparison considers low, medium, and high criticality levels and explains current quantum computing limitations.

## 6. Key Features

- Gemini LLM integration.
- LangChain prompt templates and processing chains.
- Structured AI-generated reports.
- User input validation.
- Exception handling.
- Detailed error logging.
- Environment-based API key management.
- Modular project architecture.

## 7. Error Handling and Security

The project uses a shared error-handling module:

`utils/error_handler.py`

It provides:
- Specific messages for common API errors.
- Logging of technical error details.
- Better debugging support.
- Centralized error management.

The Gemini API key is stored in a `.env` file and accessed using Python Dotenv.

Sensitive configuration files and generated logs are excluded from version control using `.gitignore`.

## 8. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/puttadolisudhathri/prompt-automation-challenge.git
```

### Step 2: Navigate to the project directory

```bash
cd prompt-automation-challenge
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure the Gemini API key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key. Never upload this file to GitHub.

## 9. How to Run the Project

Run the main application:

```bash
python main.py
```

