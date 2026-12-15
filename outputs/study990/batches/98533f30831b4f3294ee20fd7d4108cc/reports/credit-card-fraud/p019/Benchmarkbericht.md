# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49962 | 0.99847 |
| 2 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 3 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51232 | 0.99865 |
| 4 | credit-card-fraud | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82439 | 0.99930 |
| 5 | credit-card-fraud | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.78666 | 0.99909 |
| 6 | credit-card-fraud | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.58212 | 0.99858 |
| 7 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51266 | 0.99868 |
| 8 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 9 | credit-card-fraud | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51266 | 0.99868 |
| 10 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 11 | credit-card-fraud | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.49963 | 0.99851 |
| 12 | credit-card-fraud | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.79145 | 0.99912 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.32079 | -0.00070 |
| 3 | – | 2 | paired | -0.30808 | -0.00053 |
| 4 | – | 2 | paired | +0.00398 | +0.00012 |
| 5 | – | 8 | paired | -0.03375 | -0.00009 |
| 6 | – | 2 | paired | -0.23829 | -0.00060 |
| 7 | – | 10 | paired | -0.30775 | -0.00049 |
| 9 | – | 8 | paired | -0.30775 | -0.00049 |
| 11 | – | 10 | paired | -0.32078 | -0.00067 |
| 12 | – | 10 | paired | -0.02896 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.28459 | -0.00053 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.31655 | -0.00063 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01957 | -0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5344 | 0.1809 | – | 11694080 | – |
| 2 | – | – | 1.1518 | 0.2260 | – | – | – |
| 3 | – | – | 0.3993 | 0.1479 | – | 8835072 | – |
| 4 | – | – | 0.3722 | 0.1625 | – | 11079680 | – |
| 5 | – | – | 0.4534 | 0.2307 | – | 10477568 | – |
| 6 | – | – | 0.4310 | 0.1925 | – | 8007680 | – |
| 7 | – | – | 0.3834 | 0.2008 | – | 11554816 | – |
| 8 | – | – | 1.0897 | 0.2248 | – | – | – |
| 9 | – | – | 0.3866 | 0.2046 | – | 8761344 | – |
| 10 | – | – | 1.2389 | 0.3206 | – | – | – |
| 11 | – | – | 0.3803 | 0.1649 | – | 8351744 | – |
| 12 | – | – | 0.3745 | 0.1937 | – | 11894784 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
