# HS Code Classification Assistant

A web-based assistant that suggests Philippine customs codes (AHTN) from a product description. It displays hierarchical confidence levels, similar past declarations, and flags when a human should verify the result.

**Disclaimer:** This is an analytical assistance tool. It is not an official classification. Always verify with the Philippine Tariff Finder.

## Features
*   **Hierarchical Suggestions:** Predicts the code from the 2-digit Chapter down to the 8-digit AHTN subheading.
*   **Confidence Bands:** Displays High, Medium, or Low confidence at each level.
*   **Human Verification:** Shows a warning banner when the model is unsure.
*   **Similar Past Declarations:** Retrieves historical records and masked examples based on text similarity.
*   **Batch Processing:** Upload a CSV of up to 200 descriptions and download the results.
*   **Privacy-First:** Stateless design. No database, and no user inputs are stored.

## Screenshots

**Single Classification**
<img src="docs/images/single_classification.jpeg" width="600">
*The Classifier page shows the hierarchical code tree, confidence badges, and historical reference data.*

**Batch Upload**
<img src="docs/images/batch_classification.jpeg" width="600">
*The Batch tab processes multiple descriptions and provides a summary dashboard and downloadable CSV.*

**About Page**
<img src="docs/images/about.jpeg" width="600">
*The About page explains the model architecture, system scope, and data limitations.*

**User Guide**
<img src="docs/images/user_guide.jpeg" width="600">
*The Guide page provides instructions on how to read the results and write better product descriptions.*

## How It Works
The system uses a **Hierarchical Local-Classifier-Per-Parent-Node** approach:
1.  **Clean Text:** The user's description is lowercased and cleaned of excessive symbols.
2.  **Feature Extraction:** The text is converted into numbers using hashed TF-IDF features.
3.  **Hierarchical Prediction:** Instead of guessing the whole code at once, a series of smaller Logistic Regression models walk down the tree (Chapter → Heading → Subheading → AHTN). It keeps the top 5 paths alive (Beam Search) at each step to avoid early mistakes.
4.  **Confidence Calibration:** The model assigns calibrated probabilities (High, Medium, Low) to each level. A monotonic rule ensures a child level cannot have higher confidence than its parent.
5.  **Historical Retrieval:** A TF-IDF cosine similarity search looks at ~367,000 past declarations to find similar descriptions and show how they were coded.

## Project Structure

```text
hs-classifier/
├── app/               # Flask website (routes, templates, static files)
│   ├── templates/
│   ├── static/
│   └── data/
├── config/            # settings (seeds, thresholds, chapters)
├── docs/              # notes, decision logs and images
├── notebooks/         # exploration only
├── reports/           # result tables and figures
├── scripts/           # pipeline scripts, run in order
├── src/hsclf/         # core code (data, models, retrieval, evaluation)
├── tests/             # automated tests
├── requirements.txt
└── README.md
*(Note: The large raw dataset and trained model files are not included in this repository due to size limits.)*

## Tech Stack
*   **Machine Learning:** Python, scikit-learn (Logistic Regression), DuckDB, pandas.
*   **Web Application:** Flask, Jinja2, vanilla JavaScript, Bootstrap 5.

## Data Source
Bureau of Customs e2m import declarations (2023–2025), compiled by BetterGov.PH.