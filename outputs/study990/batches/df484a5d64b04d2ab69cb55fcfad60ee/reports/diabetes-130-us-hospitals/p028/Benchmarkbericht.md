# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.31299 | 0.54997 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 3 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30499 | 0.54663 |
| 4 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28142 | 0.54338 |
| 5 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 6 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30506 | 0.55290 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.32084 | 0.54937 |
| 8 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28721 | 0.53846 |
| 9 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34245 | 0.57002 |
| 10 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.35940 | 0.57727 |
| 11 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28824 | 0.55096 |
| 12 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.29696 | 0.54410 |
| 13 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.31948 | 0.54840 |
| 14 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 15 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.34143 | 0.56730 |
| 16 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.28830 | 0.54291 |
| 17 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30648 | 0.55407 |
| 18 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 0.30192 | 0.54484 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.08673 | -0.03396 |
| 3 | – | 14 | paired | -0.09388 | -0.03897 |
| 4 | – | 14 | paired | -0.11745 | -0.04222 |
| 6 | – | 5 | paired | -0.09453 | -0.03249 |
| 7 | – | 5 | paired | -0.07875 | -0.03601 |
| 8 | – | 5 | paired | -0.11237 | -0.04693 |
| 9 | – | 5 | paired | -0.05713 | -0.01537 |
| 10 | – | 14 | paired | -0.03947 | -0.00833 |
| 11 | – | 2 | paired | -0.11149 | -0.03297 |
| 12 | – | 2 | paired | -0.10277 | -0.03983 |
| 13 | – | 14 | paired | -0.07939 | -0.03719 |
| 15 | – | 2 | paired | -0.05829 | -0.01663 |
| 16 | – | 5 | paired | -0.11129 | -0.04247 |
| 17 | – | 14 | paired | -0.09239 | -0.03153 |
| 18 | – | 2 | paired | -0.09781 | -0.03909 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.06832 | -0.02610 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.09604 | -0.03526 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.08267 | -0.02851 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.09656 | -0.03462 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / raw_feature_group / BALANCED | 3/3 | -0.10099 | -0.04018 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 10.6395 | 0.1963 | – | 13041664 | – |
| 2 | – | – | 103.5570 | 0.5823 | – | – | – |
| 3 | – | – | 9.4634 | 0.1755 | – | 95555584 | – |
| 4 | – | – | 9.9392 | 0.1723 | – | 13221888 | – |
| 5 | – | – | 102.1836 | 0.7490 | – | – | – |
| 6 | – | – | 6.0285 | 0.1897 | – | 11542528 | – |
| 7 | – | – | 12.6882 | 0.2155 | – | 13881344 | – |
| 8 | – | – | 9.2510 | 0.2133 | – | 14671872 | – |
| 9 | – | – | 2.1918 | 0.1789 | – | 12664832 | – |
| 10 | – | – | 2.2203 | 0.1249 | – | 13721600 | – |
| 11 | – | – | 11.7206 | 0.2199 | – | 13225984 | – |
| 12 | – | – | 12.4302 | 0.1908 | – | 12611584 | – |
| 13 | – | – | 11.2483 | 0.2475 | – | 13393920 | – |
| 14 | – | – | 109.6022 | 0.6451 | – | – | – |
| 15 | – | – | 1.7692 | 0.1218 | – | 12009472 | – |
| 16 | – | – | 9.7684 | 0.2284 | – | 98734080 | – |
| 17 | – | – | 4.6150 | 0.1584 | – | 14651392 | – |
| 18 | – | – | 6.7301 | 0.1646 | – | 92749824 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
