# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |
| 2 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 3 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.99053 | 0.99123 |
| 4 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.90665 | 0.91228 |
| 5 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 7 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 8 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 9 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94399 | 0.94737 |
| 10 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95213 | 0.95614 |
| 11 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 12 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.93435 | 0.93860 |
| 13 | breast-cancer-wisconsin | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.89580 | 0.90351 |
| 14 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.96191 | 0.96491 |
| 15 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.91559 | 0.92105 |
| 16 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.94223 | 0.94737 |
| 17 | breast-cancer-wisconsin | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.95158 | 0.95614 |
| 18 | breast-cancer-wisconsin | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.92382 | 0.92982 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.05733 | -0.05263 |
| 3 | – | 5 | paired | +0.00000 | +0.00000 |
| 4 | – | 7 | paired | -0.07431 | -0.07018 |
| 6 | – | 5 | paired | -0.03840 | -0.03509 |
| 8 | – | 2 | paired | -0.06556 | -0.06140 |
| 9 | – | 2 | paired | -0.03716 | -0.03509 |
| 10 | – | 5 | paired | -0.03840 | -0.03509 |
| 11 | – | 2 | paired | -0.04680 | -0.04386 |
| 12 | – | 7 | paired | -0.04661 | -0.04386 |
| 13 | – | 2 | paired | -0.08535 | -0.07895 |
| 14 | – | 5 | paired | -0.02862 | -0.02632 |
| 15 | – | 7 | paired | -0.06537 | -0.06140 |
| 16 | – | 7 | paired | -0.03873 | -0.03509 |
| 17 | – | 5 | paired | -0.03895 | -0.03509 |
| 18 | – | 7 | paired | -0.05713 | -0.05263 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05037 | -0.04678 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05317 | -0.04971 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05703 | -0.05263 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04698 | -0.04386 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03202 | -0.02924 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0431 | 0.0044 | – | 24576 | – |
| 2 | – | – | 0.0045 | 0.0060 | – | – | – |
| 3 | – | – | 0.0368 | 0.0047 | – | 286720 | – |
| 4 | – | – | 0.0322 | 0.0044 | – | 16384 | – |
| 5 | – | – | 0.0085 | 0.0041 | – | – | – |
| 6 | – | – | 0.0404 | 0.0051 | – | 4096 | – |
| 7 | – | – | 0.0048 | 0.0028 | – | – | – |
| 8 | – | – | 0.0323 | 0.0051 | – | 16384 | – |
| 9 | – | – | 0.0375 | 0.0043 | – | 20480 | – |
| 10 | – | – | 0.0580 | 0.0040 | – | 20480 | – |
| 11 | – | – | 0.0492 | 0.0048 | – | 16384 | – |
| 12 | – | – | 0.0462 | 0.0030 | – | 20480 | – |
| 13 | – | – | 0.0377 | 0.0050 | – | 16384 | – |
| 14 | – | – | 0.0374 | 0.0045 | – | 16384 | – |
| 15 | – | – | 0.0326 | 0.0044 | – | 20480 | – |
| 16 | – | – | 0.0415 | 0.0047 | – | 16384 | – |
| 17 | – | – | 0.0515 | 0.0029 | – | 20480 | – |
| 18 | – | – | 0.0346 | 0.0042 | – | 20480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
