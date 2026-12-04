# Data

## raw/sce-labor-microdata-public.xlsx

Survey of Consumer Expectations (SCE) Labor Market Survey, public microdata.

- Publisher: Federal Reserve Bank of New York, Center for Microeconomic Data
- Survey page: https://www.newyorkfed.org/microeconomics/sce/labor
- Downloaded: 1 December 2026
- Contents: 36,561 survey responses (rows) from 16,222 respondents,
  March 2014 to November 2024, 120 columns. The data is on the `Data` sheet
  and the column names are on the second row.
- Column meanings: see [DATA_DICTIONARY.md](DATA_DICTIONARY.md) in this folder.

The file in `raw/` is the original download and must not be edited.

## sce-labor-questionnaire.pdf

The official questionnaire of the survey, published by the New York Fed. It
gives the exact wording, answer options and codes of every question.
Downloaded from
https://www.newyorkfed.org/medialibrary/media/research/microeconomics/interactive/downloads/sce-labor-questionnaire.pdf

## DATA_DICTIONARY.md

Explains every column used in the project: the survey code, the meaning, the
possible values and the features created in the notebook.

## Licence and attribution

The licence is on the `License` sheet of the file. It allows the data to be
reproduced, used and distributed, and requires this attribution:

> Source: Survey of Consumer Expectations, © 2013-2026 Federal Reserve Bank
> of New York (FRBNY). The SCE data are available without charge at
> http://www.newyorkfed.org/microeconomics/sce and may be used subject to
> license terms posted there. FRBNY disclaims any responsibility for this
> analysis and interpretation of Survey of Consumer Expectations data.

## processed/model_data.csv

The prepared table created by the notebook from the raw file: one row per
person and survey, with the features and the target `got_offer` (1 if the
person reported at least one job offer at the next survey, four months later).
It can be rebuilt at any time by running the notebook.
