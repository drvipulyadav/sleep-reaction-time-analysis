# Sleep restriction and reaction time

**Vipul Yadav · Behavioural neuroscience portfolio**  
An AI-assisted secondary analysis of public human data.

Did participants respond more slowly on the last recorded day than at baseline? How much does that comparison depend on the participants and days we choose?

![Daily reaction times and ranked paired changes for 18 participants](reaction-time.png)

## Findings

Of 18 participants, 16 took longer to respond on day 9 than on day 2. The group mean rose from 265.4 ms to 350.9 ms. The mean paired increase was **85.5 ms** (95% percentile bootstrap interval, 57.6 to 112.8 ms). The median increase was 81.5 ms. The average increased overall, but several individual trajectories reversed direction across days.

| Sensitivity check | Mean increase |
|---|---:|
| Day 9 compared with day 2 | 85.5 ms |
| Repeat 18 times, omitting a different person each time | 77.8 to 91.6 ms |
| Average days 7–9 within each person, then subtract day 2 | 70.0 ms |

The direction survives both checks. Using the final day alone produces a larger estimate than averaging the last three days. The two comparisons answer slightly different questions about performance at the end of the study.

## Design and limits

The CSV includes 180 daily averages from 18 people in the three-hour time-in-bed group. Days 0 and 1 were adaptation and training. Day 2 was baseline, and restriction began afterwards. For each person, the primary comparison subtracts the day 2 reaction time from day 9. The script resamples 18 participant differences with replacement 10,000 times (seed 2027) and takes the 2.5th and 97.5th percentiles.

The sample includes only one study group, so the contrast cannot isolate sleep restriction from other changes over time. The dataset has no trial-level information or sleep-stage measurements. Reaction time alone cannot tell us whether attention, perception or motor speed changed. These observations in people do not establish a mechanism in zebrafish.

This is an exploratory analysis of latency in milliseconds. The source paper analysed response speed, a different outcome. No new data were collected. ChatGPT generated the Python implementation, figure and explanatory text for this portfolio exercise. This project is not a peer-reviewed publication.

## Reproduce

Tested with Python 3.12.16. From the unzipped project folder, run

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python analyze.py
```

The calculation and tests use the Python standard library. Matplotlib draws the figure. The script writes results.json and both PNG and SVG versions of the chart. The included CSV allows offline analysis once Matplotlib is installed.

## Data and sources

- [lme4 sleepstudy documentation](https://lme4.github.io/lme4/reference/sleepstudy.html) describes the group, units and timing.
- [CSV from Rdatasets](https://github.com/vincentarelbundock/Rdatasets/blob/master/csv/lme4/sleepstudy.csv). Subject is a participant code. Reaction is daily mean latency in milliseconds. Days is the study day. The row index is ignored. Original data credit remains with the cited sources.
- Belenky G et al. (2003). Patterns of performance degradation and restoration during sleep restriction and subsequent recovery. Journal of Sleep Research, 12, 1–12.

## Next question

How would the estimate change if we could subtract the change in a comparison group with a longer sleep opportunity? Answering this requires data beyond this extract.
