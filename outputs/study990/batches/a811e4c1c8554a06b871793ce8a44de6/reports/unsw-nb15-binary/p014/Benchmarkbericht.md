# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83236 | 0.84872 |
| 2 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 3 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84096 | 0.84936 |
| 4 | unsw-nb15-binary | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.77354 | 0.78781 |
| 5 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.81590 | 0.82681 |
| 6 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 7 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 8 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.69558 | 0.73931 |
| 9 | unsw-nb15-binary | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84649 | 0.87803 |
| 10 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.84237 | 0.85322 |
| 11 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.83298 | 0.86511 |
| 12 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 0.75856 | 0.77150 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.03542 | -0.02824 |
| 3 | – | 7 | paired | -0.02664 | -0.02742 |
| 4 | – | 7 | paired | -0.09405 | -0.08896 |
| 5 | – | 6 | paired | -0.05188 | -0.05015 |
| 8 | – | 7 | paired | -0.17202 | -0.13747 |
| 9 | – | 2 | paired | -0.02091 | +0.00139 |
| 10 | – | 2 | paired | -0.02503 | -0.02342 |
| 11 | – | 6 | paired | -0.03480 | -0.01185 |
| 12 | – | 2 | paired | -0.10884 | -0.10514 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05013 | -0.03860 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05676 | -0.04813 |
| logistic | party_local | central | CORRELATION_GROUPING / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08297 | -0.07035 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4697 | 0.5296 | – | 25440256 | – |
| 2 | – | – | 14.5838 | 1.8469 | – | – | – |
| 3 | – | – | 3.2238 | 1.3663 | – | 3723264 | – |
| 4 | – | – | 0.3814 | 0.8732 | – | 25198592 | – |
| 5 | – | – | 3.3880 | 1.6883 | – | 3403776 | – |
| 6 | – | – | 10.0344 | 1.8751 | – | – | – |
| 7 | – | – | 14.2455 | 2.0551 | – | – | – |
| 8 | – | – | 0.8416 | 0.6834 | – | 4050944 | – |
| 9 | – | – | 0.6185 | 0.6212 | – | 26165248 | – |
| 10 | – | – | 4.0593 | 1.5698 | – | 3301376 | – |
| 11 | – | – | 0.6090 | 0.5340 | – | 3719168 | – |
| 12 | – | – | 0.9687 | 0.6345 | – | 4886528 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
