# Data Analysis Playbook

1. **Analysis contract:** state decision, audience, period, population, unit of analysis, metric definitions, and desired output.
2. **Profile:** record source, extraction date, row count, grain, types, keys, duplicates, missingness, invalid values, outliers, and date coverage. Preserve raw input.
3. **Validate:** define numerator, denominator, filters, time zone, currency, aggregation, and null handling. Reconcile totals against a trusted sample/source.
4. **Analyze:** start with descriptive summaries and trends. Segment only when sample size and context support it. Investigate anomalies and alternative explanations.
5. **Communicate:** label charts clearly. Separate observed facts, interpretations, hypotheses, and recommendations. State uncertainty and limitations.
6. **Act:** link each recommendation to evidence, owner, expected mechanism, and follow-up KPI. Request more data when evidence is insufficient.

**Quality gate:** another analyst can reproduce the metric and understand the exact transformations.