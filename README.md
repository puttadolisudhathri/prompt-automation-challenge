
# AI-Based Prompt Automation and Risk Assessment Using Gemini LLM

## 1. Project Overview

This project focuses on AI-based prompt automation and risk assessment using Google's Gemini Large Language Model (LLM) integrated with LangChain.

The application analyzes different automation scenarios based on their criticality levels and generates structured reports covering advantages, disadvantages, potential risks, risk mitigation strategies, and human supervision requirements.

## 2. Project Objectives

- Explore AI automation in different domains.
- Analyze risks associated with AI-based automation.
- Evaluate AI applications in low, medium, and high-criticality tasks.
- Compare Artificial Intelligence and Quantum Computing.
- Identify the importance of human supervision in critical decisions.

## 3. Project Modules

### Task 1: E-commerce Automation

**Criticality Level: Medium**

Analyzes e-commerce activities such as:
- Order tracking
- Return request processing
- Inventory management
- Customer support

The system evaluates automation benefits, limitations, risks, and mitigation strategies.

### Task 2: Medical Automation

**Criticality Level: High**

Analyzes medical activities such as:
- Medical report summarization
- Appointment scheduling
- Patient record management
- Diagnosis support

The system highlights patient safety, privacy, medical risks, and mandatory doctor supervision.

AI is used as an assistance tool and does not independently diagnose patients, prescribe medicines, or make treatment decisions.

### Task 3: AI vs Quantum Computing Comparison

**Criticality Levels: Low, Medium, and High**

Compares Artificial Intelligence and Quantum Computing using five major parameters:

1. Working Principle
2. Speed and Performance
3. Accuracy and Reliability
4. Applications
5. Risks and Limitations

The comparison discusses current quantum computing limitations and its future possibilities.

## 4. Technologies Used

- Python
- Google Gemini LLM
- LangChain
- LangChain Google GenAI
- Python Dotenv

## 5. Project Folder Structure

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
├── main.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
└── venv/
```

## 6. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Directory

```bash
cd prompt-automation-challenge
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure Gemini API Key

Create a `.env` file in the project root directory.

Add your Gemini API key:

```text
GOOGLE_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key.

**Important:** Never share or upload your actual API key to GitHub.

### Step 7: Run the Application

```bash
python main.py
```

## 7. Application Menu

After running the application, the following menu is displayed:

```text
AI PROMPT AUTOMATION PROJECT

1. E-commerce Automation
   Criticality: MEDIUM

2. Medical Automation
   Criticality: HIGH

3. AI vs Quantum Computing Comparison
   Criticality: LOW / MEDIUM / HIGH

4. Exit
```

Select an option to generate the corresponding AI-powered analysis report.

## 8. Safety and Risk Management

- API keys are stored securely using environment variables.
- Medical reports require verification by qualified healthcare professionals.
- Sensitive patient information should not be entered into prompts.
- High-risk financial transactions require human approval.
- AI-generated outputs should be reviewed before important decisions.
- Quantum computing limitations are considered when evaluating its applications.

## 9. Expected Outcomes

- AI-powered e-commerce automation risk analysis.
- Medical automation safety and risk assessment.
- AI and Quantum Computing comparison reports.
- Identification of automation opportunities and limitations.
- Recommendations for responsible AI implementation.

## 10. Conclusion

This project demonstrates the use of Google's Gemini LLM and LangChain for prompt-based automation analysis.

It explores how AI can support different industries while considering criticality, reliability, security, risk mitigation, and human supervision.

The project promotes responsible and safe adoption of AI automation.

---

**Project Title:** AI-Based Prompt Automation and Risk Assessment Using Gemini LLM

**Technologies:** Python | Gemini LLM | LangChain
