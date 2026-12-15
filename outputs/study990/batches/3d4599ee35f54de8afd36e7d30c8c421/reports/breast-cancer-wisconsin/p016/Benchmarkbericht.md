# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96230 | 0.96491 |
| 3 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 4 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.93298 | 0.93860 |
| 5 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 6 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.96149 | 0.96491 |
| 7 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 8 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.99053 | 0.99123 |
| 9 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94154 | 0.94737 |
| 10 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.94345 | 0.94737 |
| 11 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.98096 | 0.98246 |
| 12 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.92460 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.01885 | -0.01754 |
| 4 | – | 1 | paired | -0.04817 | -0.04386 |
| 6 | – | 5 | paired | -0.01947 | -0.01754 |
| 7 | – | 3 | paired | -0.03840 | -0.03509 |
| 8 | – | 3 | paired | +0.00000 | +0.00000 |
| 9 | – | 5 | paired | -0.03942 | -0.03509 |
| 10 | – | 1 | paired | -0.03770 | -0.03509 |
| 11 | – | 3 | paired | -0.00957 | -0.00877 |
| 12 | – | 5 | paired | -0.05635 | -0.05263 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02571 | -0.02339 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01596 | -0.01462 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04764 | -0.04386 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0045 | 0.0022 | – | – | – |
| 2 | – | – | 0.0306 | 0.0032 | – | 16384 | – |
| 3 | – | – | 0.0055 | 0.0023 | – | – | – |
| 4 | – | – | 0.0401 | 0.0033 | – | 24576 | – |
| 5 | – | – | 0.0043 | 0.0022 | – | – | – |
| 6 | – | – | 0.0423 | 0.0031 | – | 16384 | – |
| 7 | – | – | 0.0401 | 0.0030 | – | 290816 | – |
| 8 | – | – | 0.0264 | 0.0033 | – | 118784 | – |
| 9 | – | – | 0.0299 | 0.0034 | – | 16384 | – |
| 10 | – | – | 0.0273 | 0.0031 | – | 16384 | – |
| 11 | – | – | 0.0364 | 0.0031 | – | 16384 | – |
| 12 | – | – | 0.0297 | 0.0032 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
