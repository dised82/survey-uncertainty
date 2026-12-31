# Survey uncertainty

If 47 people out of 700 answer a survey, how much can we trust the average score?
And does it help to collect more answers?

## Question

During my internship, I built a web tool to measure how satisfied employees were
with IT services. In the pilot, 47 people answered, in a company of about 700.
This project uses simulated data to study two questions:

1. How far can the average of 47 answers be from the true average?
2. What happens if unhappy employees answer more often than the others?

## Method

- I simulate a company of 700 employees. Each one has a satisfaction score from 0 to 5.
  Because the data is simulated, I know the true average: **3.40**.
- I draw answers in two ways:
  - **Random sample:** every employee has the same chance of being chosen.
  - **Volunteers:** unhappy employees (score 0 to 2) are twice as likely to answer.
- For each survey, I compute the average and its 95% confidence interval:
  `mean ± 1.96 × s / √n`.
- I repeat each survey 1000 times and count how often the interval contains the
  true average. This is called the **coverage**. It should be close to 95%.

I wrote the statistics functions myself in plain Python, and checked the standard
deviation against NumPy (`check_numpy.py`).

## Results

| Answers | Random: average | Random: coverage | Volunteers: average | Volunteers: coverage |
|--------:|----------------:|-----------------:|--------------------:|---------------------:|
|      47 |            3.41 |            95.3% |                3.09 |                66.8% |
|     150 |            3.40 |            97.6% |                3.09 |                14.3% |
|     300 |            3.40 |            99.1% |                3.09 |                 0.1% |

![Coverage by number of answers](coverage.png)

With volunteers, the average stays near 3.09, however many people answer. More answers
only make the interval narrower, around the wrong value.

![Confidence intervals of 40 simulated surveys](intervals.png)

**Conclusion:** more answers reduce random error, but they do not remove bias.
In this simulation, 47 random answers are more reliable than 300 volunteers.

## Limits

- The data is simulated. These are not the real answers from my internship.
- "Twice as likely" is an assumption. In a real survey, the bias could be weaker,
  stronger, or in the other direction.
- The formula assumes a very large population. With 300 answers out of 700, the interval
  is too wide, which is why the random coverage goes above 95%. A finite population
  correction would fix this.

## Run it

Requires Python 3.9 or later.

```bash
pip install numpy matplotlib
python simulate.py         # results table
python check_numpy.py      # check against NumPy
python plot_coverage.py    # creates coverage.png
python plot_intervals.py   # creates intervals.png
```
