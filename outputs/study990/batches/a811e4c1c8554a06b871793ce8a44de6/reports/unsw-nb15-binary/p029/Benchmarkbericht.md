# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.72093 | 0.72549 |
| 2 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65715 | 0.65873 |
| 3 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.56347 | 0.57024 |
| 4 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 5 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80273 | 0.81621 |
| 6 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.66507 | 0.69053 |
| 7 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77044 | 0.80939 |
| 8 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.71325 | 0.72122 |
| 9 | unsw-nb15-binary | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86166 | 0.87158 |
| 10 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 11 | unsw-nb15-binary | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87265 | 0.88422 |
| 12 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67930 | 0.69925 |
| 13 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.57545 | 0.59317 |
| 14 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 15 | unsw-nb15-binary | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.86754 | 0.87849 |
| 16 | unsw-nb15-binary | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.60911 | 0.62132 |
| 17 | unsw-nb15-binary | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.51248 | 0.56800 |
| 18 | unsw-nb15-binary | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.67865 | 0.69325 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 4 | paired | -0.14646 | -0.15115 |
| 2 | – | 14 | paired | -0.21044 | -0.21805 |
| 3 | – | 14 | paired | -0.30413 | -0.30654 |
| 5 | – | 4 | paired | -0.06467 | -0.06043 |
| 6 | – | 14 | paired | -0.20252 | -0.18625 |
| 7 | – | 10 | paired | -0.09734 | -0.06757 |
| 8 | – | 10 | paired | -0.15453 | -0.15574 |
| 9 | – | 10 | paired | -0.00612 | -0.00538 |
| 11 | – | 14 | paired | +0.00506 | +0.00744 |
| 12 | – | 10 | paired | -0.18848 | -0.17771 |
| 13 | – | 4 | paired | -0.29194 | -0.28347 |
| 15 | – | 4 | paired | +0.00015 | +0.00185 |
| 16 | – | 4 | paired | -0.25828 | -0.25532 |
| 17 | – | 10 | paired | -0.35530 | -0.30896 |
| 18 | – | 14 | paired | -0.18894 | -0.18352 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.17916 | -0.17170 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12415 | -0.11535 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.23898 | -0.23920 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00031 | +0.00130 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.27873 | -0.25865 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.5967 | 1.4247 | – | 3153920 | – |
| 2 | – | – | 0.4697 | 1.0130 | – | 3604480 | – |
| 3 | – | – | 0.5205 | 1.3067 | – | 5259264 | – |
| 4 | – | – | 9.2217 | 1.6995 | – | – | – |
| 5 | – | – | 0.5907 | 1.0313 | – | 4595712 | – |
| 6 | – | – | 0.5714 | 1.3731 | – | 5210112 | – |
| 7 | – | – | 1.2524 | 1.3061 | – | 4460544 | – |
| 8 | – | – | 0.4039 | 1.2518 | – | 4726784 | – |
| 9 | – | – | 1.7799 | 1.9181 | – | 25227264 | – |
| 10 | – | – | 7.6786 | 1.4015 | – | – | – |
| 11 | – | – | 1.4092 | 1.1364 | – | 24711168 | – |
| 12 | – | – | 0.5760 | 1.3839 | – | 4304896 | – |
| 13 | – | – | 0.3524 | 0.9783 | – | 4050944 | – |
| 14 | – | – | 10.4759 | 1.8039 | – | – | – |
| 15 | – | – | 1.1052 | 1.1133 | – | 25497600 | – |
| 16 | – | – | 0.4456 | 1.2122 | – | 3174400 | – |
| 17 | – | – | 0.3924 | 1.2975 | – | 4796416 | – |
| 18 | – | – | 0.4363 | 1.4384 | – | 4800512 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
