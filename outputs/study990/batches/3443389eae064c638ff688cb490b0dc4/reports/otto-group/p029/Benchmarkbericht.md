# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31475 | 0.51382 |
| 3 | otto-group | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43965 | 0.61967 |
| 4 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38558 | 0.52295 |
| 5 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.29255 | 0.47390 |
| 6 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 7 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31021 | 0.49144 |
| 8 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.28668 | 0.48481 |
| 9 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31167 | 0.47083 |
| 10 | otto-group | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46164 | 0.63421 |
| 11 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30788 | 0.49402 |
| 12 | otto-group | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32131 | 0.51939 |
| 13 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30078 | 0.50436 |
| 14 | otto-group | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32813 | 0.51648 |
| 15 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.30850 | 0.48990 |
| 16 | otto-group | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37033 | 0.53612 |
| 17 | otto-group | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42901 | 0.62096 |
| 18 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.38511 | -0.25323 |
| 3 | – | 6 | paired | -0.26007 | -0.14512 |
| 4 | – | 18 | paired | -0.30971 | -0.24160 |
| 5 | – | 18 | paired | -0.40274 | -0.29064 |
| 7 | – | 1 | paired | -0.38965 | -0.27561 |
| 8 | – | 18 | paired | -0.40861 | -0.27973 |
| 9 | – | 1 | paired | -0.38819 | -0.29622 |
| 10 | – | 1 | paired | -0.23822 | -0.13284 |
| 11 | – | 6 | paired | -0.39183 | -0.27077 |
| 12 | – | 1 | paired | -0.37855 | -0.24766 |
| 13 | – | 6 | paired | -0.39893 | -0.26042 |
| 14 | – | 18 | paired | -0.36716 | -0.24806 |
| 15 | – | 6 | paired | -0.39121 | -0.27489 |
| 16 | – | 6 | paired | -0.32939 | -0.22867 |
| 17 | – | 18 | paired | -0.26628 | -0.14358 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.39621 | -0.28224 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.36353 | -0.26403 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.37241 | -0.25751 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.25486 | -0.14051 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.38154 | -0.25205 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.1553 | 0.1443 | – | – | – |
| 2 | – | – | 1.4230 | 0.0600 | – | 2699264 | – |
| 3 | – | – | 2.4863 | 0.1011 | – | 13406208 | – |
| 4 | – | – | 1.5107 | 0.0945 | – | 1331200 | – |
| 5 | – | – | 1.3701 | 0.0581 | – | 2007040 | – |
| 6 | – | – | 5.6740 | 0.1265 | – | – | – |
| 7 | – | – | 1.4287 | 0.0811 | – | 2093056 | – |
| 8 | – | – | 1.5626 | 0.0568 | – | 2252800 | – |
| 9 | – | – | 1.3595 | 0.0718 | – | 2932736 | – |
| 10 | – | – | 1.9219 | 0.0549 | – | 12419072 | – |
| 11 | – | – | 1.1038 | 0.0635 | – | 3903488 | – |
| 12 | – | – | 1.4750 | 0.0867 | – | 1933312 | – |
| 13 | – | – | 1.3118 | 0.0606 | – | 3264512 | – |
| 14 | – | – | 1.2498 | 0.0907 | – | 1449984 | – |
| 15 | – | – | 1.2866 | 0.0655 | – | 3395584 | – |
| 16 | – | – | 1.3366 | 0.0569 | – | 2859008 | – |
| 17 | – | – | 2.1361 | 0.1109 | – | 11296768 | – |
| 18 | – | – | 5.9288 | 0.1168 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
