# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49963 | 0.99851 |
| 2 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 3 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51266 | 0.99868 |
| 4 | credit-card-fraud | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.78666 | 0.99909 |
| 5 | credit-card-fraud | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.79145 | 0.99912 |
| 6 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.49962 | 0.99847 |
| 7 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51232 | 0.99865 |
| 8 | credit-card-fraud | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.82439 | 0.99930 |
| 9 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.58212 | 0.99858 |
| 10 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 11 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 12 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.51266 | 0.99868 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.32078 | -0.00067 |
| 3 | – | 11 | paired | -0.30775 | -0.00049 |
| 4 | – | 10 | paired | -0.03375 | -0.00009 |
| 5 | – | 11 | paired | -0.02896 | -0.00005 |
| 6 | – | 10 | paired | -0.32079 | -0.00070 |
| 7 | – | 2 | paired | -0.30808 | -0.00053 |
| 8 | – | 2 | paired | +0.00398 | +0.00012 |
| 9 | – | 2 | paired | -0.23829 | -0.00060 |
| 12 | – | 10 | paired | -0.30775 | -0.00049 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01957 | -0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.31655 | -0.00063 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.28459 | -0.00053 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4975 | 0.2274 | – | 9138176 | – |
| 2 | – | – | 0.9703 | 0.2260 | – | – | – |
| 3 | – | – | 0.3985 | 0.2605 | – | 10043392 | – |
| 4 | – | – | 0.4686 | 0.2327 | – | 10444800 | – |
| 5 | – | – | 0.3884 | 0.2525 | – | 12357632 | – |
| 6 | – | – | 0.4580 | 0.1644 | – | 10104832 | – |
| 7 | – | – | 0.5168 | 0.1792 | – | 6307840 | – |
| 8 | – | – | 0.4645 | 0.2329 | – | 9924608 | – |
| 9 | – | – | 0.4389 | 0.2489 | – | 8126464 | – |
| 10 | – | – | 1.2678 | 0.2370 | – | – | – |
| 11 | – | – | 1.0216 | 0.2338 | – | – | – |
| 12 | – | – | 0.5665 | 0.2271 | – | 6918144 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
