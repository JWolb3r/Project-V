# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.12936 | 0.45593 |
| 2 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.31996 | 0.69137 |
| 3 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.34384 | 0.71350 |
| 4 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.17687 | 0.52977 |
| 5 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.15311 | 0.50772 |
| 6 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.14342 | 0.51621 |
| 7 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.32709 | 0.68212 |
| 8 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.15830 | 0.51466 |
| 9 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 10 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.14211 | 0.47860 |
| 11 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.17466 | 0.53776 |
| 12 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 13 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16311 | 0.54267 |
| 14 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.13970 | 0.47169 |
| 15 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.15600 | 0.52221 |
| 16 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 17 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.20157 | 0.59533 |
| 18 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.16998 | 0.54903 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 16 | paired | -0.21935 | -0.26401 |
| 2 | – | 16 | paired | -0.02874 | -0.02857 |
| 3 | – | 9 | paired | -0.00399 | -0.00385 |
| 4 | – | 9 | paired | -0.17095 | -0.18757 |
| 5 | – | 12 | paired | -0.19634 | -0.20992 |
| 6 | – | 12 | paired | -0.20602 | -0.20144 |
| 7 | – | 12 | paired | -0.02235 | -0.03553 |
| 8 | – | 9 | paired | -0.18952 | -0.20269 |
| 10 | – | 16 | paired | -0.20659 | -0.24134 |
| 11 | – | 16 | paired | -0.17404 | -0.18218 |
| 13 | – | 9 | paired | -0.18471 | -0.17468 |
| 14 | – | 12 | paired | -0.20974 | -0.24596 |
| 15 | – | 9 | paired | -0.19183 | -0.19513 |
| 17 | – | 16 | paired | -0.14713 | -0.12461 |
| 18 | – | 12 | paired | -0.17947 | -0.16861 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.18826 | -0.18610 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01836 | -0.02265 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.19748 | -0.21798 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.18992 | -0.20673 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.18290 | -0.18857 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.3314 | 1.4434 | – | 3964928 | – |
| 2 | – | – | 9.8529 | 1.3954 | – | 26062848 | – |
| 3 | – | – | 14.1464 | 1.4153 | – | 24068096 | – |
| 4 | – | – | 9.5419 | 1.6382 | – | 4935680 | – |
| 5 | – | – | 7.3715 | 1.4963 | – | 5857280 | – |
| 6 | – | – | 9.3800 | 1.5788 | – | 4931584 | – |
| 7 | – | – | 12.8031 | 1.3223 | – | 26046464 | – |
| 8 | – | – | 8.8948 | 1.1600 | – | 3907584 | – |
| 9 | – | – | 41.9721 | 1.7490 | – | – | – |
| 10 | – | – | 9.4852 | 1.6070 | – | 3244032 | – |
| 11 | – | – | 5.2525 | 1.3182 | – | 4837376 | – |
| 12 | – | – | 46.2510 | 1.9672 | – | – | – |
| 13 | – | – | 6.6675 | 1.5196 | – | 5287936 | – |
| 14 | – | – | 7.5139 | 1.6158 | – | 3956736 | – |
| 15 | – | – | 8.2160 | 1.3250 | – | 3416064 | – |
| 16 | – | – | 41.8177 | 1.5359 | – | – | – |
| 17 | – | – | 5.8696 | 1.5414 | – | 3387392 | – |
| 18 | – | – | 10.5485 | 1.3211 | – | 4268032 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
