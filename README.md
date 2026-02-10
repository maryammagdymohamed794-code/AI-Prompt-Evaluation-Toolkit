# AI Prompt Evaluation Toolkit

## Overview
The **AI Prompt Evaluation Toolkit** is a professional desktop application designed for AI Model Evaluation specialists and RLHF (Reinforcement Learning from Human Feedback) annotators. It simulates the high-standard workflows used by industry leaders like Outlier, Remotasks, and Scale AI.

This toolkit allows for systematic evaluation of AI-generated responses across multiple critical categories, including instruction following, accuracy, reasoning, and linguistic quality (Arabic & English).

## Features
-   **Side-by-Side Comparison**: Compare multiple AI responses for the same prompt.
-   **Professional Scoring**: Evaluate responses based on 13+ industry-standard categories.
-   **Automated Metrics**: Real-time calculation of Average Scores, Weighted Scores, and Quality Percentages.
-   **Visual Dashboard**: Interactive charts showing score distributions and model performance using Matplotlib.
-   **Multi-format Export**: Generate reports in CSV, Excel, JSON, TXT, and PDF.
-   **Modern GUI**: Built with CustomTkinter for a sleek, dark-themed professional experience.
-   **Search & Filter**: Easily navigate through past evaluations and filter by category.

## Technologies
-   **Python 3.12**
-   **CustomTkinter** (Modern UI)
-   **Pandas & NumPy** (Data Processing)
-   **Matplotlib** (Visualization)
-   **FPDF2** (PDF Generation)
-   **OpenPyXL** (Excel Support)

## Installation
1.  **Clone the repository**:
    ```bash
    git clone https://github.com/YOUR_USERNAME/AI-Prompt-Evaluation-Toolkit.git
    cd AI-Prompt-Evaluation-Toolkit
    ```
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the application**:
    ```bash
    python -m src.app
    ```

## Project Structure
```
AI-Prompt-Evaluation-Toolkit/
├── datasets/           # Sample prompts and responses
├── exports/            # Generated evaluation reports
├── src/                # Source code
│   ├── app.py          # Main GUI Application
│   ├── evaluator.py    # Evaluation logic
│   ├── scoring.py      # Scoring calculations
│   ├── visualization.py # Chart generation
│   └── ...
├── requirements.txt
└── README.md
```

## How To Use
1.  **Load Data**: Import your prompts and responses via the Dashboard or Settings.
2.  **Evaluate**: Select a prompt and rate the AI response using the sliders.
3.  **Review**: Check the automated metrics to see which model performed best.
4.  **Export**: Save your findings as a professional PDF or CSV report.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
