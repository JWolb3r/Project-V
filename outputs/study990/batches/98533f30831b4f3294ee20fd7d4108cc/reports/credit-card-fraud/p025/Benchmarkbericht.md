# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.66640 | 0.99895 |
| 2 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 3 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.55032 | 0.99875 |
| 4 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.70809 | 0.99902 |
| 5 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49967 | 0.99868 |
| 6 | credit-card-fraud | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62192 | 0.99881 |
| 7 | credit-card-fraud | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78777 | 0.99907 |
| 8 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.51266 | 0.99868 |
| 9 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.52375 | 0.99861 |
| 10 | credit-card-fraud | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77025 | 0.99902 |
| 11 | credit-card-fraud | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78683 | 0.99919 |
| 12 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.55011 | 0.99844 |
| 13 | credit-card-fraud | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60559 | 0.99882 |
| 14 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 15 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49964 | 0.99854 |
| 16 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 17 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.62763 | 0.99888 |
| 18 | credit-card-fraud | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.59609 | 0.99882 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 16 | paired | -0.15400 | -0.00023 |
| 3 | – | 14 | paired | -0.27008 | -0.00042 |
| 4 | – | 14 | paired | -0.11232 | -0.00016 |
| 5 | – | 2 | paired | -0.32073 | -0.00049 |
| 6 | – | 14 | paired | -0.19848 | -0.00037 |
| 7 | – | 2 | paired | -0.03264 | -0.00011 |
| 8 | – | 16 | paired | -0.30775 | -0.00049 |
| 9 | – | 14 | paired | -0.29665 | -0.00056 |
| 10 | – | 14 | paired | -0.05016 | -0.00016 |
| 11 | – | 16 | paired | -0.03357 | +0.00002 |
| 12 | – | 16 | paired | -0.27029 | -0.00074 |
| 13 | – | 16 | paired | -0.21482 | -0.00035 |
| 15 | – | 2 | paired | -0.32077 | -0.00063 |
| 17 | – | 2 | paired | -0.19278 | -0.00030 |
| 18 | – | 2 | paired | -0.22431 | -0.00035 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.17108 | -0.00040 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08823 | -0.00015 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.19570 | -0.00034 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.29952 | -0.00047 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.24526 | -0.00042 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3514 | 0.1962 | – | 6328320 | – |
| 2 | – | – | 1.2604 | 0.2643 | – | – | – |
| 3 | – | – | 0.3872 | 0.1617 | – | 7864320 | – |
| 4 | – | – | 0.3512 | 0.1889 | – | 9232384 | – |
| 5 | – | – | 0.2824 | 0.1683 | – | 8716288 | – |
| 6 | – | – | 0.4168 | 0.1824 | – | 11366400 | – |
| 7 | – | – | 0.3769 | 0.2113 | – | 11571200 | – |
| 8 | – | – | 0.4324 | 0.2406 | – | 8728576 | – |
| 9 | – | – | 0.3643 | 0.1894 | – | 6868992 | – |
| 10 | – | – | 0.3621 | 0.1675 | – | 8421376 | – |
| 11 | – | – | 0.4241 | 0.2178 | – | 13570048 | – |
| 12 | – | – | 0.4053 | 0.2338 | – | 9187328 | – |
| 13 | – | – | 0.3973 | 0.2148 | – | 10113024 | – |
| 14 | – | – | 0.9294 | 0.2576 | – | – | – |
| 15 | – | – | 0.3926 | 0.1692 | – | 12570624 | – |
| 16 | – | – | 0.9241 | 0.2465 | – | – | – |
| 17 | – | – | 0.3552 | 0.2162 | – | 9068544 | – |
| 18 | – | – | 0.3575 | 0.1525 | – | 11907072 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
