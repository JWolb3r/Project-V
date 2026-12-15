# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 3 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 4 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87686 | 0.88596 |
| 5 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88446 | 0.89474 |
| 6 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88896 | 0.89474 |
| 7 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.80743 | 0.82456 |
| 8 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93435 | 0.93860 |
| 9 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.88690 | 0.89474 |
| 10 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94287 | 0.94737 |
| 11 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.92532 | 0.92982 |
| 12 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.89347 | 0.90351 |
| 13 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.93221 | 0.93860 |
| 14 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87807 | 0.88596 |
| 15 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 16 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.87686 | 0.88596 |
| 17 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.96149 | 0.96491 |
| 18 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.94154 | 0.94737 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 4 | – | 1 | paired | -0.10429 | -0.09649 |
| 5 | – | 2 | paired | -0.10607 | -0.09649 |
| 6 | – | 2 | paired | -0.10157 | -0.09649 |
| 7 | – | 3 | paired | -0.17352 | -0.15789 |
| 8 | – | 1 | paired | -0.04680 | -0.04386 |
| 9 | – | 1 | paired | -0.09425 | -0.08772 |
| 10 | – | 1 | paired | -0.03828 | -0.03509 |
| 11 | – | 3 | paired | -0.05564 | -0.05263 |
| 12 | – | 1 | paired | -0.08768 | -0.07895 |
| 13 | – | 2 | paired | -0.05832 | -0.05263 |
| 14 | – | 3 | paired | -0.10288 | -0.09649 |
| 15 | – | 2 | paired | -0.02904 | -0.02632 |
| 16 | – | 3 | paired | -0.10410 | -0.09649 |
| 17 | – | 3 | paired | -0.01947 | -0.01754 |
| 18 | – | 2 | paired | -0.04899 | -0.04386 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.09928 | -0.09064 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.05423 | -0.04971 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.06650 | -0.06140 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.04383 | -0.04094 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.12646 | -0.11696 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0060 | 0.0038 | – | – | – |
| 2 | – | – | 0.0078 | 0.0027 | – | – | – |
| 3 | – | – | 0.0043 | 0.0035 | – | – | – |
| 4 | – | – | 0.0314 | 0.0041 | – | 16384 | – |
| 5 | – | – | 0.0452 | 0.0043 | – | 16384 | – |
| 6 | – | – | 0.0360 | 0.0061 | – | 16384 | – |
| 7 | – | – | 0.0424 | 0.0066 | – | 16384 | – |
| 8 | – | – | 0.0344 | 0.0047 | – | 159744 | – |
| 9 | – | – | 0.0406 | 0.0040 | – | 16384 | – |
| 10 | – | – | 0.0330 | 0.0042 | – | 16384 | – |
| 11 | – | – | 0.0360 | 0.0040 | – | 135168 | – |
| 12 | – | – | 0.0663 | 0.0042 | – | 20480 | – |
| 13 | – | – | 0.0376 | 0.0043 | – | 20480 | – |
| 14 | – | – | 0.0393 | 0.0050 | – | 20480 | – |
| 15 | – | – | 0.0580 | 0.0066 | – | 385024 | – |
| 16 | – | – | 0.0314 | 0.0045 | – | 20480 | – |
| 17 | – | – | 0.0309 | 0.0044 | – | 16384 | – |
| 18 | – | – | 0.0543 | 0.0064 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
