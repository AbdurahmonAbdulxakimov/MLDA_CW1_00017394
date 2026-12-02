# Predicting job offers from the New York Fed Labor Market Survey

Coursework 1 for 6COSC017C Machine Learning and Data Analytics (WIUT, 2026–2027).

## The question

**Will a person receive at least one job offer in the next four months?**

The model reads a person's answers at one survey (current job, pay, job
satisfaction, job-search activity and their own expectations) and predicts
whether they report a job offer at the next survey, four months later.
The project also compares the model with each person's own stated chance of
getting an offer.

- Type: supervised learning, binary classification, imbalanced classes
- Deployed app: _link to be added after deployment_

## Dataset

Survey of Consumer Expectations (SCE) Labor Market Survey, public microdata,
Federal Reserve Bank of New York. 36,561 survey responses from 16,222
respondents, March 2014 to November 2024, 120 variables.

- Survey page: https://www.newyorkfed.org/microeconomics/sce/labor
- Download: https://www.newyorkfed.org/medialibrary/media/research/microeconomics/interactive/downloads/sce-labor-microdata-public.xlsx
- Questionnaire: https://www.newyorkfed.org/medialibrary/media/research/microeconomics/interactive/downloads/sce-labor-questionnaire.pdf

See [data/README.md](data/README.md) for the licence terms and attribution.

## Project structure

```
├── data/
│   ├── raw/          original file from the New York Fed (not edited)
│   └── processed/    cleaned data created by the notebook
├── notebooks/        Jupyter notebook: load, EDA, preparation, models, evaluation
├── app/              multi-page Streamlit application
│   └── pages/
├── src/              code shared by the notebook and the app
├── models/           trained models saved for the app
├── requirements.txt  Python dependencies
├── LICENSE           MIT licence (code only)
└── README.md
```

## Setup

Requires Python 3.10 or newer.

```bash
git clone <repository-url>
cd MLDA_CW1_00017394

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run the notebook

```bash
jupyter lab notebooks/
```

Run all cells from top to bottom. The notebook reads `data/raw/` and writes
the cleaned data to `data/processed/` and the trained models to `models/`.

## Run the app

```bash
streamlit run app/Home.py
```

## Licence

The code in this repository is released under the MIT licence (see
[LICENSE](LICENSE)). The dataset is owned by the Federal Reserve Bank of
New York and is used under its own licence terms (see
[data/README.md](data/README.md)).
