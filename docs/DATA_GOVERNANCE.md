# Data governance and methodology

## Minimum requirements for real datasets

Before ingesting a real dataset, record:

- Publisher and original source URL
- Licence or terms permitting reuse
- Retrieval date and version
- Geographic and time coverage
- Definitions of each crime category
- Whether values are reported incidents, registered cases, chargesheets, or another measure
- Missingness, revisions, and known collection biases

## Privacy and aggregation

Use aggregated statistics. Exclude personal identifiers and precise incident-level coordinates. Suppress small cells where disclosure could expose individuals. Do not join crime statistics to personal profiles.

## Interpretation

Recorded case counts are affected by reporting behaviour, policing practices, classification, and data completeness. A higher count does not by itself establish a higher underlying crime rate. Rates require a suitable, documented population denominator and comparable time periods.

## Modelling policy

The initial release intentionally contains no predictive policing, individual risk scoring, or automated enforcement recommendations. Any future statistical model must have a clear public-interest purpose, documented limitations, independent review, and safeguards against discriminatory use.
