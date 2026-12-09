# AI-Based Tech Stack Recommender

A small, runnable content-based recommendation system created for Artificial Intelligence Project 3 (DecodeLabs Industrial Training Kit, Batch 2026).

## What it does
- Accepts a user's technical skills/interests (minimum three distinct entries).
- Represents job-role skill descriptions and the user profile using TF-IDF.
- Calculates cosine similarity between the user profile and each role.
- Sorts roles by similarity and displays the Top 3 matches.
- Includes a clearly labelled starter/trending fallback for users who have not entered a profile.

## Technology
Python, Streamlit, pandas-free CSV data handling, scikit-learn (TfidfVectorizer and cosine_similarity).

## Project structure
```text
tech_stack_recommender_project/
├── app.py
├── recommendation_engine.py
├── run_cli.py
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
├── LINKEDIN_POST.md
├── data/
│   └── raw_skills.csv
└── tests/
    └── test_recommender.py
```

## Run locally
1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended).
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the web app:
   ```bash
   streamlit run app.py
   ```
6. Open the local URL printed by Streamlit (usually `http://localhost:8501`).

### Run without the web interface
```bash
python run_cli.py
```
Enter at least three different skills separated by commas, for example:
`Python, SQL, Machine Learning, Statistics`

## Algorithm
1. **Ingestion:** collect at least three distinct user skills/interests.
2. **Vectorization:** combine each role's skills into a text document and transform the documents plus the user profile into TF-IDF vectors.
3. **Scoring:** calculate cosine similarity between the user vector and every role vector.
4. **Sorting and filtering:** sort scores in descending order and return the Top 3.

Cosine similarity:
`cos(A, B) = (A · B) / (||A|| × ||B||)`

TF-IDF gives higher importance to terms that are useful for distinguishing documents and lower importance to terms common across many documents.

## Dataset
`data/raw_skills.csv` is a small, manually prepared demonstration dataset of technology roles, associated skills, and descriptions. It is included so the project runs without downloading an external dataset. Extend it with more roles and carefully normalized skill labels for broader coverage.

## Test
```bash
python -m unittest discover -s tests -v
```

## Limitations
- Recommendations depend on the coverage and quality of the included role/skill dataset.
- Similarity scores measure text-feature overlap, not a candidate's actual employability or guaranteed career fit.
- Synonyms and spelling variations may reduce matches unless normalized in the dataset.
- This is a content-based baseline, not a trained deep-learning or collaborative-filtering model.

## GitHub publishing checklist
- Create a public repository named `ai-tech-stack-recommender`.
- Upload the contents of this folder (not the ZIP inside itself).
- Confirm `README.md`, source files, dataset, and report are visible.
- Add a screenshot of the running app after testing it locally.
- Do not upload virtual environments, API keys, passwords, or personal data.
