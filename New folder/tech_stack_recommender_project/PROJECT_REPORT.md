# Project Report: AI-Based Tech Stack Recommender

## 1. Introduction
A recommendation system helps users discover relevant options from a larger collection. This project recommends technology career roles by comparing a user's technical skills and interests with the skills associated with each role.

## 2. Aim
To develop a simple content-based recommendation system that accepts user preferences, measures similarity with technology-role profiles, and displays the Top 3 recommendations.

## 3. Objectives
- Collect a minimum of three user skills or interests.
- Convert text features into numerical TF-IDF vectors.
- Calculate similarity using cosine similarity.
- Rank career roles in descending order of similarity.
- Display a concise Top 3 result.
- Provide a starter fallback for users who have not yet supplied preferences.

## 4. Scope
The demonstration dataset contains 12 technology roles, including Data Scientist, Machine Learning Engineer, Backend Developer, DevOps Engineer, Cloud Engineer, Cybersecurity Analyst, and AI Engineer. The dataset can be extended with additional roles and skills.

## 5. Methodology
The project follows the Input–Process–Output model:
- **Input:** user-entered skills/interests.
- **Process:** TF-IDF feature extraction, cosine similarity scoring, sorting, and Top-N filtering.
- **Output:** three highest-scoring career-role recommendations.

## 6. Algorithm
1. Read the role and skill dataset from `data/raw_skills.csv`.
2. Accept user skills and remove blank/duplicate entries.
3. Validate that at least three distinct skills are provided.
4. Convert role skill descriptions and the user profile into TF-IDF vectors using a shared vocabulary.
5. Calculate cosine similarity between the user vector and every role vector.
6. Sort the roles by score in descending order.
7. Return and display the first three roles.

## 7. Core Concepts
**Content-Based Filtering:** recommends items based on their attributes and the user's stated preferences. It does not require historical behavior from other users.

**TF-IDF:** Term Frequency measures how often a term appears in a document. Inverse Document Frequency reduces the weight of terms that occur across many documents. Their combination helps emphasize more distinctive terms.

**Cosine Similarity:** measures the angle-based similarity between two vectors. A higher score indicates stronger alignment in this non-negative TF-IDF representation.

Formula: cosine similarity = (A dot B) / (magnitude of A × magnitude of B).

## 8. Tools and Technologies
- Python 3.10+
- Streamlit for the user interface
- scikit-learn for TF-IDF and cosine similarity
- CSV for the sample dataset

## 9. Dataset Description
The included `raw_skills.csv` contains three fields: `job_role`, `skills`, and `description`. It is a sample dataset prepared for this project, not a downloaded industry dataset. Each row describes one career role and its associated skills.

## 10. Expected Output
After entering at least three skills, the application displays the Top 3 matching roles, their descriptions, relevant skills, and cosine-similarity match percentages. For example, a profile containing Python, SQL, and Machine Learning should rank roles whose skill descriptions overlap with those terms.

## 11. Cold-Start Handling
A new user may not have supplied any preferences. The interface therefore offers a clearly labelled starter list. The project also validates the onboarding input and asks the user to provide at least three distinct skills before personalized scoring.

## 12. Testing
- Valid input with three or more distinct skills should return up to three ranked roles.
- Fewer than three distinct skills should raise a validation message.
- Repeated skills should be counted only once.
- The starter fallback should return a small list without claiming it is personalized.

## 13. Limitations
The quality of recommendations depends on the dataset. The system does not understand every synonym automatically and does not evaluate experience, education, location, salary, or current job demand. Similarity percentages are algorithmic scores, not probabilities of employment.

## 14. Future Enhancements
- Expand the role dataset using verified sources.
- Add skill synonym normalization and user feedback.
- Include experience level, preferred domain, and learning goals.
- Save user profiles and allow rating-based refinement.
- Compare the baseline with other recommendation approaches.

## 15. Conclusion
The project demonstrates the core workflow of a content-based recommendation engine: collecting preferences, mapping text to TF-IDF vectors, calculating cosine similarity, ranking results, and presenting a Top 3 list. It applies the main concepts and pipeline described in the Project 3 training PDF.
