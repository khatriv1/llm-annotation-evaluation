# LLM Annotation Evaluation

Code for testing how well LLMs label text when the prompt changes. There are five annotation tasks, one folder each. In every task, the LLM labels are compared with human labels for each prompting technique.

## How it works

![Text and a rubric go into a prompting technique, and the LLM label is compared with the human label](docs/how-it-works.svg)

## Tasks

| Folder | Task | Labels |
|---|---|---|
| `bloom_taxonomy/` | Classify learning outcomes by Bloom's Taxonomy | 6 categories, one yes or no decision per category |
| `course_alignment/` | Rate how well course descriptions match learning objectives | Score from 1 to 5 |
| `course_alignment/sight_alignment_evaluation/` | Classify YouTube comments on math lecture videos (SIGHT dataset) | 9 categories |
| `go_emotions/` | Classify emotions in Reddit comments (GoEmotions dataset) | 28 emotions, more than one per comment |
| `mathdial/` | Classify teacher moves in math tutoring dialogues (MathDial dataset) | 4 categories |

## Prompting techniques

Bloom, course alignment, SIGHT and GoEmotions each run nine techniques:

1. Zero-shot
2. Few-shot
3. Chain of Thought (CoT)
4. Self-Consistency
5. Auto-CoT
6. Contrastive CoT
7. Rephrase and Respond
8. Take a Step Back
9. Active Prompting

MathDial runs five of them (zero-shot, few-shot, self-consistency, Auto-CoT and active prompting). The MathDial and GoEmotions folders also include automatic prompt optimization (`apo_optimization/`) and a DSPy version (`dspy_implementation/`).

## How to run

Each folder is its own project with a README, a `requirements.txt` and a `main.py`.

```bash
git clone https://github.com/khatriv1/llm-annotation-evaluation.git
cd llm-annotation-evaluation/bloom_taxonomy   # or another folder
pip install -r requirements.txt
cp config_example.py config.py                # then add your OpenAI API key
python main.py
```

The README in each folder has the details. Use Python 3.10 or 3.11 for `course_alignment/`, because its package versions are pinned. The code calls the OpenAI API, so an API key is needed. The datasets are not included in this repository.

## Related paper

Bloom's Taxonomy and MathDial are also two of the four annotation tasks studied in:

Xu, Z., Khatri, V., Dai, Y., Liu, X., Li, S., Zhang, X., & Yu, R. (2026). Enhancing LLM-Based Data Annotation with Error Decomposition. LAK 2026. [Paper](https://doi.org/10.1145/3785022.3785070)

The data and code for that paper are in the AEQUITAS Lab repository: https://github.com/AEQUITAS-Lab/Data-Annotation-LAK-2026

## History

These projects started as four separate repositories. They are merged here with their commit history.
