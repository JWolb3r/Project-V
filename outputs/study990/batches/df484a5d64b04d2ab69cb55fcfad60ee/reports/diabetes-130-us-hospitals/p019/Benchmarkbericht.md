# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29549 | 0.54489 |
| 3 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29061 | 0.54361 |
| 4 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38118 | 0.58147 |
| 5 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38445 | 0.58313 |
| 6 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.26299 | 0.54037 |
| 8 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.28011 | 0.54589 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.30344 | 0.55190 |
| 10 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.38616 | 0.58314 |
| 11 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.29030 | 0.54521 |
| 12 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.10424 | -0.03904 |
| 3 | – | 1 | paired | -0.10911 | -0.04032 |
| 4 | – | 6 | paired | -0.01841 | -0.00391 |
| 5 | – | 12 | paired | -0.01442 | -0.00246 |
| 7 | – | 6 | paired | -0.13660 | -0.04502 |
| 8 | – | 12 | paired | -0.11876 | -0.03971 |
| 9 | – | 12 | paired | -0.09543 | -0.03370 |
| 10 | – | 1 | paired | -0.01357 | -0.00079 |
| 11 | – | 6 | paired | -0.10928 | -0.04017 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01546 | -0.00239 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.10461 | -0.03806 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.11987 | -0.04126 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 96.1779 | 0.6576 | – | – | – |
| 2 | – | – | 13.8826 | 0.4663 | – | 25407488 | – |
| 3 | – | – | 12.4707 | 0.5881 | – | 25534464 | – |
| 4 | – | – | 15.4987 | 0.5654 | – | 98734080 | – |
| 5 | – | – | 15.9806 | 0.5178 | – | 96247808 | – |
| 6 | – | – | 105.0652 | 0.8197 | – | – | – |
| 7 | – | – | 14.9776 | 0.5083 | – | 23920640 | – |
| 8 | – | – | 16.4365 | 0.5896 | – | 28049408 | – |
| 9 | – | – | 19.1138 | 0.4807 | – | 27930624 | – |
| 10 | – | – | 16.2497 | 0.4502 | – | 93511680 | – |
| 11 | – | – | 15.2468 | 0.5273 | – | 26533888 | – |
| 12 | – | – | 107.3417 | 0.6714 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
