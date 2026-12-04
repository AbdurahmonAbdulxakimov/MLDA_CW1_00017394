# Data dictionary

This file explains every column and number used in the project.
The exact wording of each question is in the official questionnaire,
`sce-labor-questionnaire.pdf`, in this folder. The "survey code" column below
is the question code used in that questionnaire and in the raw Excel file.

## How to read the data

- One row is **one person answering the survey once**.
- The same person answers up to three times, four months apart, and keeps the same `userid`.
- Money is in **US dollars per year**. Chances are in **percent, from 0 to 100**.
- An empty cell means the question was **not asked to that person** (for example,
  people without a job are not asked about their current job) or was not answered.

## 1. Columns taken from the raw file

| Column in the project | Survey code | Meaning | Values |
|---|---|---|---|
| `userid` | userid | Respondent ID | Number; the same person has the same ID in every survey |
| `date` | date | Month of the survey | YYYYMM, for example 201411 = November 2014 |
| `l1m`, `l1y` | L1 | Month and year the person started the current job | Month 1 to 12; year (1949 means "before 1950") |
| `earnings` | L3 | Pay at the current job before taxes, including bonuses, overtime, tips and commissions | US dollars per year |
| `employer_type` | LMtype | Type of employer at the current job | 1 = government, 2 = private for-profit company, 3 = non-profit, 4 = family business, 5 = other |
| `lm5_1` to `lm5_10` | LM5 | Benefits the employer provides, one column per benefit (list below) | 1 = yes, 0 = no |
| `sat_pay` | LMsat1 | Satisfaction with pay at the current job | 1 = very dissatisfied, 2 = somewhat dissatisfied, 3 = neither, 4 = somewhat satisfied, 5 = very satisfied |
| `sat_benefits` | LMsat2 | Satisfaction with other aspects of the job (benefits, leave, flexible hours) | 1 to 5, same scale as `sat_pay` |
| `skill_fit` | LMsat3 | How well the job fits the person's experience and skills | 1 = very poor fit ... 7 = very good fit |
| `promotion_chance` | LMsat4 | Opportunities for promotion with the current employer over the next three years | 1 = very poor ... 7 = very good |
| `sat_overall` | LMsat5 | Overall satisfaction with the current job | 1 to 5, same scale as `sat_pay` |
| `js5` | JS5 | People **without** a job: did anything in the last 4 weeks to look for work | 1 = yes, 2 = no |
| `js6` | JS6 | People **with** a job: did anything in the last 4 weeks to look for new work | 1 = yes, may leave the current job; 2 = yes, an additional job; 3 = no |
| `js8_1` to `js8_13` | JS8 | Job search methods used in the last 4 weeks, one column per method (list below) | 1 = yes, 0 = no |
| `search_hours` | JS9 | Hours spent on job search in the last 7 days (asked only to people who are searching) | Hours |
| `reservation_wage` | RW2a | Lowest wage or salary, before taxes, the person would accept for a new job | US dollars, in the unit given by `reservation_wage_unit` |
| `reservation_wage_unit` | RW2b | Unit of `reservation_wage` (asked until 2016; from 2017 the amount is always yearly) | 1 = hour, 2 = week, 3 = two weeks, 4 = month, 5 = year |
| `offers_received` | NL1 | Number of job offers received in the last 4 months (asked since November 2014) | 0 to 9; 10 means "10 or more" |
| `oo2e` | OO2e | People **with** a job: own percent chance of getting at least one job offer from another employer in the next 4 months | 0 to 100 |
| `oo2u` | OO2u | People **without** a job: own percent chance of getting at least one job offer in the next 4 months | 0 to 100 |
| `chance_same_employer` | OO1, item 2 | Own percent chance of being employed with the same employer four months from now | 0 to 100 |

Note on `oo2e` and `oo2u`: the question text of OO2e asks about an offer "from
another employer", which only makes sense for people who have a job, and in the
data `oo2e` is filled for 97% of people with a job and `oo2u` for 79% of people
without a job (never both). The short routing notes printed next to these two
questions in the questionnaire appear the other way round. The project follows
the question wording and the data.

### Benefits (`lm5_1` to `lm5_10`)

1. Traditional pension plan
2. Employer contribution to a retirement account
3. Health insurance
4. Dental or vision insurance
5. Health care or dependent care flexible spending account
6. Housing or housing subsidy
7. Life or disability insurance
8. Commuter benefits
9. Childcare assistance
10. Other

### Job search methods (`js8_1` to `js8_13`)

1. Had at least one job interview
2. Contacted an employer directly online or by e-mail
3. Contacted an employer directly by other means, including in person
4. Contacted an employment agency or career center
5. Contacted friends or relatives
6. Contacted former co-workers, supervisors or business associates
7. Contacted current employees at other companies
8. Applied to a job posting online
9. Applied to a job opening found in other ways, including help wanted ads
10. Checked union or professional registers
11. Looked at job postings online
12. Looked at job postings elsewhere, including help wanted ads
13. Posted a resume online or updated a career networking profile

## 2. Features created in the notebook

| Feature | How it is made | Values |
|---|---|---|
| `year` | Year of the survey, from `date` | 2014 to 2024 |
| `employed` | Whether the person has a job now (has a job start year `l1y`) | 1 = yes, 0 = no |
| `tenure_years` | Time in the current job: survey date minus job start date | Years |
| `n_benefits` | Number of benefits the employer provides (sum of `lm5_1` to `lm5_10`) | 0 to 10 |
| `searching` | Whether the person looked for work in the last 4 weeks (`js5` = 1, or `js6` = 1 or 2) | 1 = yes, 0 = no |
| `n_search_methods` | Number of job search methods used (sum of `js8_1` to `js8_13`) | 0 to 13; 0 for people who are not searching |
| `had_interview` | Whether the person had at least one job interview in the last 4 weeks (`js8_1`) | 1 = yes, 0 = no |
| `reservation_wage` | Lowest acceptable pay converted to a yearly amount (hour x 2080, week x 52, two weeks x 26, month x 12) | US dollars per year |
| `expected_offer_chance` | The person's own percent chance of getting a job offer in the next 4 months (`oo2e` for people with a job, `oo2u` for people without) | 0 to 100 |
| `employer_government`, `employer_private`, `employer_nonprofit`, `employer_family`, `employer_other` | One column per employer type, made from `employer_type` | 1 = this type, 0 = not |

## 3. The target

| Column | Meaning | Values |
|---|---|---|
| `got_offer` | Whether the person reported at least one job offer (`offers_received` > 0) at their **next** survey, four months later | 1 = got an offer, 0 = no offer |

About 15% of rows have `got_offer` = 1.

## 4. Values treated as errors

| Column | Rule | Reason |
|---|---|---|
| `earnings` | Below 1,000 or above 1,000,000 dollars a year is set to missing | Not a realistic yearly pay; most likely typed in the wrong unit |
| `reservation_wage` | After conversion, below 5,000 or above 500,000 dollars a year is set to missing | Same reason |
| `search_hours` | Above 168 is set to missing | A week has only 168 hours |

## 5. Example: reading one row of `processed/model_data.csv`

A person surveyed in March 2022 (`date` = 202203):

| Column | Value | Reading |
|---|---|---|
| `employed` | 1 | Has a job |
| `tenure_years` | 5.9 | Started this job about six years ago |
| `earnings` | 200000 | Earns 200,000 dollars a year |
| `employer_private` | 1 | Works for a private company |
| `n_benefits` | 5 | The employer provides five of the listed benefits |
| `sat_pay` | 4 | Somewhat satisfied with pay |
| `sat_overall` | 3 | Neither satisfied nor dissatisfied overall |
| `skill_fit` | 6 | The job fits their skills well (6 out of 7) |
| `searching` | 1 | Looked for new work in the last 4 weeks |
| `search_hours` | 10 | Spent 10 hours searching in the last 7 days |
| `n_search_methods` | 7 | Used seven different search methods |
| `had_interview` | 1 | Had at least one interview |
| `reservation_wage` | 280000 | Would not accept a new job for less than 280,000 dollars a year |
| `offers_received` | 1 | Received one job offer in the previous 4 months |
| `expected_offer_chance` | 59 | Thinks there is a 59% chance of an offer in the next 4 months |
| `chance_same_employer` | 75 | Thinks there is a 75% chance of staying with the same employer |
| `got_offer` | 1 | At the next survey (July 2022) the person reported at least one job offer |
