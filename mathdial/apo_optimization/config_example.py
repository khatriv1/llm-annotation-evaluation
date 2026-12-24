# MathDial APO Configuration Example
# Copy this file to config.py (in this folder) and update it with your values

# OpenAI API key
OPENAI_API_KEY = "your-openai-api-key-here"  # Replace with your OpenAI API key

# Model
MODEL_NAME = "gpt-3.5-turbo"
MODEL_ID = MODEL_NAME

# Data
VALIDATION_SAMPLE_SIZE = 100
ACTIVE_POOL_PATH = "../data/active_prompting_pool_20.csv"

# Number of conversations used to score each rubric, one APO run per size
EVALUATION_SAMPLE_SIZES = [2, 4, 9]

# Teacher moves
TEACHER_MOVES = ["generic", "focus", "probing", "telling"]

ACCURACY_THRESHOLD = 0.5

# Output
RESULTS_DIR = "results"
