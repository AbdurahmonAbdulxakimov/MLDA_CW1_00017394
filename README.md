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

What each column and number means is explained in
[data/DATA_DICTIONARY.md](data/DATA_DICTIONARY.md). The official questionnaire
with the exact wording of every question is in
[data/sce-labor-questionnaire.pdf](data/sce-labor-questionnaire.pdf).

See [data/README.md](data/README.md) for the licence terms and attribution.

## Project structure

```
├── data/
│   ├── raw/          original file from the New York Fed (not edited)
│   ├── processed/    prepared table created by the notebook and used by the app
│   ├── DATA_DICTIONARY.md            what each column and number means
│   └── sce-labor-questionnaire.pdf   official survey questionnaire
├── notebooks/
│   └── job_offer_prediction.ipynb   load, EDA, preparation, models, evaluation
├── app/
│   ├── Home.py       dashboard with the main numbers
│   ├── helpers.py    functions shared by the pages
│   └── pages/        data exploration, preprocessing, model training, prediction
├── requirements.txt  Python dependencies
├── Dockerfile        container that runs the app
├── LICENSE           MIT licence (code only)
└── README.md
```

## Setup

Requires Python 3.12 or newer.

```bash
git clone <repository-url>
cd MLDA_CW1_00017394

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run the notebook

```bash
jupyter lab notebooks/job_offer_prediction.ipynb
```

Run all cells from top to bottom. The notebook reads the file in `data/raw/`
and writes the prepared table to `data/processed/model_data.csv`.

## Run the app

```bash
streamlit run app/Home.py
```

The app opens at http://localhost:8501.

## Run the app with Docker

```bash
docker build -t job-offer-app .
docker run -p 8501:8501 job-offer-app
```

## Licence

The code in this repository is released under the MIT licence (see
[LICENSE](LICENSE)). The dataset is owned by the Federal Reserve Bank of
New York and is used under its own licence terms (see
[data/README.md](data/README.md)).
