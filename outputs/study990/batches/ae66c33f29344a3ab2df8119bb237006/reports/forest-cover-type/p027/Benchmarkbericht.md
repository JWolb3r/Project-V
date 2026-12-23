# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29899 | 0.56049 |
| 3 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.24621 | 0.55042 |
| 4 | forest-cover-type | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.33217 | 0.66941 |
| 5 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.20606 | 0.52693 |
| 6 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 7 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32965 | 0.67082 |
| 8 | forest-cover-type | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.20616 | 0.52236 |
| 9 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26536 | 0.56982 |
| 10 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 11 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.26591 | 0.54069 |
| 12 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.22265 | 0.52579 |
| 13 | forest-cover-type | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.20292 | 0.53235 |
| 14 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.20771 | 0.52031 |
| 15 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.32729 | 0.66862 |
| 16 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.20829 | 0.53783 |
| 17 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.17941 | 0.50205 |
| 18 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.23497 | 0.54568 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.23764 | -0.16359 |
| 3 | – | 6 | paired | -0.28900 | -0.17413 |
| 4 | – | 6 | paired | -0.20304 | -0.05513 |
| 5 | – | 6 | paired | -0.32915 | -0.19761 |
| 7 | – | 10 | paired | -0.20037 | -0.05555 |
| 8 | – | 1 | paired | -0.33047 | -0.20172 |
| 9 | – | 10 | paired | -0.26466 | -0.15655 |
| 11 | – | 10 | paired | -0.26412 | -0.18568 |
| 12 | – | 1 | paired | -0.31398 | -0.19830 |
| 13 | – | 10 | paired | -0.32710 | -0.19401 |
| 14 | – | 6 | paired | -0.32751 | -0.20423 |
| 15 | – | 1 | paired | -0.20933 | -0.05546 |
| 16 | – | 6 | paired | -0.32692 | -0.18672 |
| 17 | – | 10 | paired | -0.35062 | -0.22431 |
| 18 | – | 1 | paired | -0.30166 | -0.17840 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.28687 | -0.15029 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.26772 | -0.13654 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.30506 | -0.19154 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.26779 | -0.14266 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.29776 | -0.18944 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 47.4619 | 1.1166 | – | – | – |
| 2 | – | – | 11.9008 | 0.6773 | – | 12361728 | – |
| 3 | – | – | 10.1110 | 0.7745 | – | 11206656 | – |
| 4 | – | – | 7.1177 | 0.6845 | – | 17678336 | – |
| 5 | – | – | 7.8048 | 0.7287 | – | 11210752 | – |
| 6 | – | – | 47.1074 | 0.9186 | – | – | – |
| 7 | – | – | 7.6811 | 0.6496 | – | 13803520 | – |
| 8 | – | – | 7.8138 | 0.7773 | – | 25137152 | – |
| 9 | – | – | 10.6903 | 0.6888 | – | 11694080 | – |
| 10 | – | – | 41.4090 | 1.0276 | – | – | – |
| 11 | – | – | 8.9369 | 0.6443 | – | 13180928 | – |
| 12 | – | – | 12.2642 | 0.7387 | – | 18833408 | – |
| 13 | – | – | 7.5479 | 0.6615 | – | 17969152 | – |
| 14 | – | – | 10.1490 | 0.6830 | – | 11206656 | – |
| 15 | – | – | 9.1929 | 0.6534 | – | 20111360 | – |
| 16 | – | – | 10.1036 | 0.8271 | – | 11206656 | – |
| 17 | – | – | 11.4636 | 0.7084 | – | 12206080 | – |
| 18 | – | – | 10.1039 | 0.6347 | – | 13189120 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
