# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.76724 | 0.98337 |
| 2 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78660 | 0.98494 |
| 3 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78556 | 0.98481 |
| 4 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78765 | 0.98506 |
| 5 | scania-aps-failure | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79495 | 0.98469 |
| 6 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.77058 | 0.98400 |
| 7 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 8 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.75073 | 0.98319 |
| 9 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79366 | 0.98519 |
| 10 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80640 | 0.98613 |
| 11 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79958 | 0.98525 |
| 12 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78660 | 0.98494 |
| 13 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.79535 | 0.98506 |
| 14 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.75755 | 0.98306 |
| 15 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 16 | scania-aps-failure | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.75909 | 0.98294 |
| 17 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 18 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.78357 | 0.98475 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.10990 | -0.00638 |
| 2 | – | 15 | paired | -0.09819 | -0.00531 |
| 3 | – | 7 | paired | -0.09159 | -0.00494 |
| 4 | – | 15 | paired | -0.09715 | -0.00519 |
| 5 | – | 15 | paired | -0.08984 | -0.00556 |
| 6 | – | 7 | paired | -0.10657 | -0.00575 |
| 8 | – | 15 | paired | -0.13406 | -0.00706 |
| 9 | – | 17 | paired | -0.08488 | -0.00456 |
| 10 | – | 15 | paired | -0.07839 | -0.00412 |
| 11 | – | 7 | paired | -0.07757 | -0.00450 |
| 12 | – | 17 | paired | -0.09194 | -0.00481 |
| 13 | – | 17 | paired | -0.08319 | -0.00469 |
| 14 | – | 7 | paired | -0.11960 | -0.00669 |
| 16 | – | 17 | paired | -0.11945 | -0.00681 |
| 18 | – | 17 | paired | -0.09497 | -0.00500 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.09991 | -0.00535 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.08597 | -0.00479 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.09429 | -0.00513 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.10640 | -0.00625 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.10586 | -0.00560 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9569 | 0.0965 | – | 23371776 | – |
| 2 | – | – | 0.5163 | 0.2032 | – | 5165056 | – |
| 3 | – | – | 0.4718 | 0.0932 | – | 3973120 | – |
| 4 | – | – | 0.4983 | 0.1071 | – | 5013504 | – |
| 5 | – | – | 1.1250 | 0.2234 | – | 22618112 | – |
| 6 | – | – | 0.3278 | 0.1155 | – | 5656576 | – |
| 7 | – | – | 3.6399 | 0.2355 | – | – | – |
| 8 | – | – | 0.3849 | 0.1159 | – | 4603904 | – |
| 9 | – | – | 0.4480 | 0.1026 | – | 4636672 | – |
| 10 | – | – | 0.2643 | 0.0961 | – | 4636672 | – |
| 11 | – | – | 0.3595 | 0.0885 | – | 4960256 | – |
| 12 | – | – | 0.4727 | 0.1667 | – | 5423104 | – |
| 13 | – | – | 0.2968 | 0.1075 | – | 5865472 | – |
| 14 | – | – | 0.4327 | 0.0955 | – | 4624384 | – |
| 15 | – | – | 3.2814 | 0.2144 | – | – | – |
| 16 | – | – | 0.7882 | 0.1193 | – | 25018368 | – |
| 17 | – | – | 3.8173 | 0.3649 | – | – | – |
| 18 | – | – | 0.3707 | 0.1289 | – | 4390912 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
