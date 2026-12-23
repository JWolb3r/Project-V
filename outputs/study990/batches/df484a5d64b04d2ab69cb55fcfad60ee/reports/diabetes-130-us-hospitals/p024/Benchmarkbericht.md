# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33230 | 0.56464 |
| 2 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.25667 | 0.54190 |
| 3 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23612 | 0.54067 |
| 4 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23566 | 0.54291 |
| 5 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23448 | 0.54254 |
| 6 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.34016 | 0.56934 |
| 7 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 8 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36198 | 0.55838 |
| 9 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 10 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.37468 | 0.56285 |
| 11 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.36343 | 0.55806 |
| 12 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.24075 | 0.54032 |
| 13 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.33930 | 0.56463 |
| 14 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23399 | 0.53954 |
| 15 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 16 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29303 | 0.54957 |
| 17 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 18 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 0.29201 | 0.55279 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.06728 | -0.02075 |
| 2 | – | 17 | paired | -0.14220 | -0.04370 |
| 3 | – | 17 | paired | -0.16275 | -0.04493 |
| 4 | – | 7 | paired | -0.16407 | -0.04101 |
| 5 | – | 17 | paired | -0.16439 | -0.04306 |
| 6 | – | 17 | paired | -0.05871 | -0.01626 |
| 8 | – | 9 | paired | -0.03760 | -0.02701 |
| 10 | – | 7 | paired | -0.02504 | -0.02107 |
| 11 | – | 17 | paired | -0.03544 | -0.02754 |
| 12 | – | 9 | paired | -0.15884 | -0.04507 |
| 13 | – | 7 | paired | -0.06043 | -0.01930 |
| 14 | – | 9 | paired | -0.16560 | -0.04585 |
| 15 | – | 7 | paired | -0.16504 | -0.04067 |
| 16 | – | 9 | paired | -0.10656 | -0.03582 |
| 18 | – | 7 | paired | -0.10772 | -0.03114 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13761 | -0.04018 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07936 | -0.03174 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.14536 | -0.04064 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09737 | -0.02770 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08086 | -0.02747 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.2192 | 0.2189 | – | 99205120 | – |
| 2 | – | – | 1.5494 | 0.2119 | – | 13033472 | – |
| 3 | – | – | 1.5709 | 0.2061 | – | 14491648 | – |
| 4 | – | – | 1.6100 | 0.2043 | – | 12562432 | – |
| 5 | – | – | 0.2443 | 0.1933 | – | 99467264 | – |
| 6 | – | – | 0.5883 | 0.1840 | – | 13410304 | – |
| 7 | – | – | 103.8749 | 0.6776 | – | – | – |
| 8 | – | – | 21.2151 | 0.6677 | – | 12558336 | – |
| 9 | – | – | 102.6298 | 0.6637 | – | – | – |
| 10 | – | – | 25.7188 | 0.4209 | – | 12083200 | – |
| 11 | – | – | 25.0343 | 0.4375 | – | 12595200 | – |
| 12 | – | – | 1.6682 | 0.2221 | – | 12894208 | – |
| 13 | – | – | 2.0955 | 0.1411 | – | 92512256 | – |
| 14 | – | – | 1.9691 | 0.2123 | – | 11636736 | – |
| 15 | – | – | 0.2756 | 0.1443 | – | 13684736 | – |
| 16 | – | – | 0.7855 | 0.1391 | – | 15659008 | – |
| 17 | – | – | 104.8674 | 0.7574 | – | – | – |
| 18 | – | – | 0.5190 | 0.1812 | – | 11595776 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
