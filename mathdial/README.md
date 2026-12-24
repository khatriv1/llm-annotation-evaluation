# MathDial Teacher Move Classification System

A comprehensive evaluation and optimization framework for classifying teacher pedagogical moves in math tutoring conversations using the **MathDial** dataset. This project includes three major components:

1. **Baseline Evaluation Framework** - Traditional prompting techniques
2. **APO Optimization** - Automatic Prompt Optimization for rubric refinement
3. **DSPy Implementation** - Data-driven learning approach without predefined rubrics

---

## Table of Contents

* [Project Overview](#project-overview)
* [Teacher Move Categories](#teacher-move-categories)
* [System Components](#system-components)
  * [1. Baseline Evaluation](#1-baseline-evaluation)
  * [2. APO Optimization](#2-apo-optimization)
  * [3. DSPy Implementation](#3-dspy-implementation)
* [Installation](#installation)
* [Dataset Structure](#dataset-structure)
* [Usage Guide](#usage-guide)
* [Evaluation](#evaluation)

---

## Project Overview

This project evaluates and optimizes different approaches for classifying **teacher utterances** in math tutoring conversations into pedagogical move categories. The system analyzes how teachers guide students through math problems using three distinct methodologies.

---

## Teacher Move Categories

| Category    | Definition                                                     | Example                                           |
| ----------- | -------------------------------------------------------------- | ------------------------------------------------- |
| **Generic** | General conversational elements with limited pedagogical value | "Hi, how are you doing with the word problem?"    |
| **Focus**   | Guides the student to specific aspects for direct progress     | "So what should you do next?"                     |
| **Probing** | Explores underlying concepts and understanding                 | "Why do you think you need to add these numbers?" |
| **Telling** | Reveals parts of the solution when the student is stuck        | "You need to add … to … to get your answer."      |

---

## Project Structure

```text
mathdial/
├── data/                                  # not included, see Dataset Structure
│   ├── hold_out150.csv                    # Test set (150 teacher utterances)
│   ├── active_prompting_pool_20.csv       # Active prompting pool (20 teacher utterances)
│   ├── apo_training_100.csv               # APO optimization set (100 teacher utterances)
│   └── dspy_300.csv                       # DSPy training set (300 teacher utterances)
│
├── prompting/
│   ├── zero_shot.py                       # Direct classification
│   ├── few_shot.py                        # With 12 examples
│   ├── auto_cot.py                        # Chain-of-thought reasoning
│   ├── self_consistency.py                # Multiple reasoning paths
│   └── active_prompt.py                   # Uncertainty sampling
│
├── utils/
│   ├── data_loader.py                     # Data processing utilities
│   ├── mathdial_rubric.py                 # Move definitions & rubric
│   └── metrics.py                         # Evaluation metrics
│
├── evaluation/
│   ├── evaluate_zero_shot.py
│   ├── evaluate_few_shot.py
│   ├── evaluate_auto_cot.py
│   ├── evaluate_self_consistency.py
│   └── evaluate_active_prompt.py
│
├── apo_optimization/                       # APO SYSTEM
│   ├── mathdial_apo_system.py            # Core APO rubric optimizer
│   ├── run_apo.py                        # Automated APO runner
│   ├── config_example.py                 # Copy to config.py (APO settings)
│   ├── apo_copies/                       # Generated during runtime
│   │   ├── prompting/                    # Modified prompting copies
│   │   └── utils/                        # Modified rubric files
│   └── results/                          # APO output
│       ├── optimized_rubrics_eval2.json
│       ├── optimized_rubrics_eval4.json
│       └── optimized_rubrics_eval9.json
│
├── dspy_implementation/                    # DSPY SYSTEM
│   ├── dspy_mathdial_classifier.py       # GPT-3.5 base classifier
│   ├── dspy_mathdial_classifier_gpt5.py  # GPT-5 reasoning model
│   ├── run_dspy_mathdial_experiments.py  # GPT-3.5 experiments runner
│   ├── run_dspy_mathdial_gpt5.py        # GPT-5 experiments runner
│   └── results/                          # DSPy output
│       ├── dspy_mathdial_results_*.csv
│       ├── dspy_mathdial_summary.json
│       ├── mathdial_module_*_learned.json
│       └── dspy_mathdial_*_chart.png
│
├── results/                               # Main output directory
├── config_example.py                      # Copy to config.py (main settings)
├── main.py                                # Main baseline evaluation script
├── requirements.txt                       # Python dependencies
└── README.md                              # This file
```

---

## System Components

### 1. Baseline Evaluation

Traditional prompting techniques for classification using predefined rubrics.

**Key Files:**
- `prompting/` - Contains 5 prompting techniques
- `utils/mathdial_rubric.py` - Teacher move definitions
- `evaluation/` - Individual technique evaluators
- `main.py` - Run all baseline techniques

### 2. APO Optimization (`apo_optimization/`)

**Automatic Prompt Optimization** to refine rubric definitions while keeping prompts at baseline.

**Key Features:**
- Generates 5 rubric variations automatically
- Tests each variation with all 5 prompting techniques
- Uses the 100 teacher utterances in `apo_training_100.csv` for optimization
- Preserves `hold_out150.csv` for final testing
- Creates modified copies in `apo_copies/` during runtime

**APO Process:**
1. Generate 5 alternative rubric definitions using GPT
2. Test each rubric with all prompting techniques
3. Select best-performing rubric based on accuracy
4. Output optimized rubrics for 2, 4, and 9 conversation samples

### 3. DSPy Implementation (`dspy_implementation/`)

**Data-driven approach** that learns from examples without predefined rubrics.

**Key Features:**
- NO predefined rubric required - learns from data
- Uses Chain-of-Thought reasoning
- Trains with 100, 200, 300 sample configurations
- Supports both GPT-3.5 and GPT-5 models
- Bootstrap few-shot optimization

**DSPy Training:**
1. Load training examples from `dspy_300.csv`
2. Learn patterns using BootstrapFewShot optimization
3. Generate reasoning chains for classification
4. Test on `hold_out150.csv`

---

## Installation

### Prerequisites

* Python **3.10 or newer** (tested with 3.12)
* OpenAI API key with GPT-3.5/GPT-4/GPT-5 access
* **8 GB** RAM minimum

### Setup

```bash
# Clone repository
git clone https://github.com/khatriv1/llm-annotation-evaluation.git
cd llm-annotation-evaluation/mathdial

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create the settings files, then add your OpenAI API key to both
cp config_example.py config.py
cp apo_optimization/config_example.py apo_optimization/config.py   # only for APO
```

---

## Dataset Structure

The data files are not included in this repository. The scripts expect these files:

| File in `data/` | Used for | Teacher utterances | Conversations |
|---|---|---|---|
| `hold_out150.csv` | Test set | 150 | 24 |
| `apo_training_100.csv` | APO optimization | 100 | 17 |
| `dspy_300.csv` | DSPy training | 300 | 52 |
| `active_prompting_pool_20.csv` | Active prompting examples | 20 | 4 |

Each row is one conversation turn, in the format `Teacher: (move)text` or `<student name>: text`. The main columns are `qid`, `question`, `student_incorrect_solution`, `student_profile` and `conversation`.

---

## Usage Guide

### Running Baseline Evaluation

```bash
# Run all baseline techniques
python main.py

# Run individual technique
python evaluation/evaluate_zero_shot.py
```

### Running APO Optimization

```bash
cd apo_optimization

# Run automated APO (2-3 hours)
python run_apo.py
# Select option 1 for full optimization

# Check system requirements
python run_apo.py
# Select option 3
```

**APO Output:**
- `results/optimized_rubrics_eval2.json` - 2 conversations
- `results/optimized_rubrics_eval4.json` - 4 conversations  
- `results/optimized_rubrics_eval9.json` - 9 conversations

### Running DSPy Experiments

```bash
cd dspy_implementation

# GPT-3.5 experiments (standard)
python run_dspy_mathdial_experiments.py

# GPT-3.5 with fresh API calls (no cache)
python run_dspy_mathdial_experiments.py --clear-cache

# GPT-5 experiments (reasoning model)
python run_dspy_mathdial_gpt5.py

# GPT-5 with fresh API calls
python run_dspy_mathdial_gpt5.py --clear-cache
```

**DSPy Output:**
- `results/dspy_mathdial_results_*.csv` - Individual results
- `results/dspy_mathdial_summary.json` - Performance summary
- `results/mathdial_module_*_learned.json` - Learned patterns
- `results/dspy_mathdial_*_comparison_chart.png` - Visualizations

---

## Evaluation

The scripts save all scores in the `results/` folders. Baseline and DSPy scores use the same test set, `hold_out150.csv`. The scores printed during APO use the APO optimization set.

### Evaluation Metrics

All approaches evaluated using:
- **Accuracy**: Exact match percentage
- **Cohen's κ**: Agreement beyond chance
- **Krippendorff's α**: Reliability measure
- **ICC**: Intraclass correlation
- **Per-move accuracy**: Performance by category

---

## Advanced Features

### APO Rubric Generation

The APO system generates variations like:

```python
# Baseline
"focus": "Seeking strategy, guiding focus, recalling information"

# Optimized variant
"focus": "Questions or statements that orient students toward 
         the next step or relevant problem information"
```

### DSPy Learning Examples

DSPy learns patterns such as:

```python
# Input
teacher_utterance: "Can you explain your thinking?"
context: "Student just provided an answer"

# DSPy reasoning
"This is a probing move because the teacher is asking 
 the student to justify their reasoning"
```

---

## Configuration Options

### Model Selection

- Baseline techniques: `MODEL_ID` in `config.py`
- APO: `MODEL_NAME` in `apo_optimization/config.py`
- DSPy: GPT-3.5 in `dspy_mathdial_classifier.py`, GPT-5 in `dspy_mathdial_classifier_gpt5.py`

### Sample Sizes

- APO: 2, 4, 9 conversations (~10, 20, 50 utterances)
- DSPy: 100, 200, 300 training examples

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `No module named config` | Copy `config_example.py` to `config.py` |
| DSPy cache issues | Run with `--clear-cache` flag |
| Memory errors | Reduce sample size |
| Missing data files | Check `data/` folder contents |

---

## Citation

```bibtex
@article{macina2023mathdial,
  title={MathDial: A Dialogue Tutoring Dataset with Rich Pedagogical Properties},
  author={Macina, Jakub and others},
  journal={arXiv preprint arXiv:2305.14536},
  year={2023}
}
```
