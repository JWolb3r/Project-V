# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 2 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82166 | 0.83412 |
| 3 | unsw-nb15-binary | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.83757 | 0.85436 |
| 4 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 5 | unsw-nb15-binary | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.82544 | 0.84010 |
| 6 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.81575 | 0.82500 |
| 7 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.74716 | 0.77281 |
| 8 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 9 | unsw-nb15-binary | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.77609 | 0.78479 |
| 10 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.76227 | 0.78740 |
| 11 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.84645 | 0.86287 |
| 12 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 0.75901 | 0.76495 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.04612 | -0.04284 |
| 3 | – | 4 | paired | -0.03021 | -0.02260 |
| 5 | – | 8 | paired | -0.04215 | -0.03668 |
| 6 | – | 8 | paired | -0.05185 | -0.05177 |
| 7 | – | 8 | paired | -0.12043 | -0.10397 |
| 9 | – | 1 | paired | -0.09131 | -0.09185 |
| 10 | – | 1 | paired | -0.10513 | -0.08924 |
| 11 | – | 1 | paired | -0.02095 | -0.01377 |
| 12 | – | 4 | paired | -0.10877 | -0.11201 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.05456 | -0.05038 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.06770 | -0.06128 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 3 / raw_feature_group / BALANCED | 3/3 | -0.08338 | -0.07658 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.3096 | 1.7131 | – | – | – |
| 2 | – | – | 1.4212 | 0.7409 | – | 2490368 | – |
| 3 | – | – | 0.7888 | 0.7532 | – | 23121920 | – |
| 4 | – | – | 8.8350 | 1.9417 | – | – | – |
| 5 | – | – | 0.7136 | 0.7958 | – | 23887872 | – |
| 6 | – | – | 4.8839 | 1.4642 | – | 3248128 | – |
| 7 | – | – | 0.3124 | 0.7316 | – | 2891776 | – |
| 8 | – | – | 11.4521 | 1.7448 | – | – | – |
| 9 | – | – | 3.1203 | 1.8540 | – | 24719360 | – |
| 10 | – | – | 0.6952 | 0.6734 | – | 3313664 | – |
| 11 | – | – | 0.7041 | 0.6010 | – | 3489792 | – |
| 12 | – | – | 3.3374 | 1.1193 | – | 3309568 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
