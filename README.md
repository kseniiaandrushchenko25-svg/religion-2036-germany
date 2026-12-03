# Religion in Germany, 2036 (individual homework, Sociology)

Data: EVS Trend File 1981-2017, GESIS ZA7503 v3.0.0 (https://doi.org/10.4232/1.14021), Germany, five waves (1981, 1990, 1999, 2008, 2017).
The data file is not included (licence). Download the Stata version from GESIS, then:

    pip install -r requirements.txt
    python analysis.py path/to/ZA7503_v3-0-0.dta

Or open `religion2036_germany.ipynb` (same analysis as notebook, with outputs and charts; put the .dta file next to it or edit `DTA` in the first cells).

## Measures (codes checked against the ZA7503 codebook)
Believing: believes in God (F050). Belonging: belongs to a denomination (F024). Practice: attends services at least monthly (F028 codes 1-3). Cohort: X002; weights: S017; "don't know / no answer" excluded.

## West and East
East Germany enters the sample only in 1990 and is far less religious than the West, so one pooled series would mix generational change with a change in sample composition. West and East are analysed separately; "Germany (mix)" weights them 81/19 (assumption). Berlin is dropped (mixed, small samples). Region comes from X048_EVS (1981-1999) and NUTS-1 codes (2008: x048a_n1, 2017: X048H_N1).

## Method
Weighted shares by wave and birth cohort; logistic model logit(p) = a + b*birth year + c*survey year (age is absorbed by these two terms). Forecast for 2027 and 2036 applies the model to the adult population of that year, built from the 2017 sample (ages 18-90, new cohorts at the average size of the youngest sampled cohorts, mortality ignored). Two ranges. Core range: 5th-95th bootstrap percentile (300 draws), widened to include the "cohort replacement only" scenario (no change within generations). Full range: central estimate +/- 1.645 x sqrt(sd_bootstrap^2 + sd_model^2), where sd_model is the back-cast RMSE of the same dimension (West and East pooled: believing 7.1, belonging 7.7, practice 5.9 pp) scaled by sqrt(horizon/9), because the back-casts looked 9 years ahead and 2036 is 19 years after the last wave; widened to include the cohort-only scenario and clipped to 0-100. Neither is a formal confidence interval; the full range is an assumption-based allowance for model error (only 9 back-test values, errors assumed to grow with the square root of the horizon, the same allowance for West and East). Back-cast: West fitted on 1981-99 -> 2008, on 1981-2008 -> 2017; East fitted on 1990-2008 -> 2017; compared with a "no change" baseline.

## Limits
Five waves, linear period effect, small East sample in 2017 (n~380), West belonging drops sharply in 2017 (85.5 -> 72.2), which no model fitted on earlier waves anticipates.
