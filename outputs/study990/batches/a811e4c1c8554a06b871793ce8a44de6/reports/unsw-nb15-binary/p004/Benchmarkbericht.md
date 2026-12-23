# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86360 | 0.87300 |
| 2 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 3 | unsw-nb15-binary | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86388 | 0.87318 |
| 4 | unsw-nb15-binary | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84540 | 0.86848 |
| 5 | unsw-nb15-binary | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.85510 | 0.87392 |
| 6 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 7 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.86387 | 0.87318 |
| 8 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 9 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 0.84534 | 0.86838 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.00380 | -0.00364 |
| 3 | – | 8 | paired | -0.00371 | -0.00360 |
| 4 | – | 6 | paired | -0.02238 | -0.00848 |
| 5 | – | 2 | paired | -0.01230 | -0.00272 |
| 7 | – | 6 | paired | -0.00391 | -0.00378 |
| 9 | – | 8 | paired | -0.02225 | -0.00840 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.00999 | -0.00528 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01280 | -0.00493 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.2290 | 1.5053 | – | 4567040 | – |
| 2 | – | – | 14.3176 | 2.3985 | – | – | – |
| 3 | – | – | 4.3635 | 1.7249 | – | 23977984 | – |
| 4 | – | – | 0.8668 | 0.7880 | – | 24338432 | – |
| 5 | – | – | 0.9556 | 0.9602 | – | 25358336 | – |
| 6 | – | – | 7.7263 | 1.5704 | – | – | – |
| 7 | – | – | 6.1822 | 1.4972 | – | 2920448 | – |
| 8 | – | – | 14.8821 | 2.0605 | – | – | – |
| 9 | – | – | 0.8912 | 0.7330 | – | 4878336 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
