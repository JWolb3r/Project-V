# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48749 | 0.91934 |
| 2 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48701 | 0.91908 |
| 5 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 6 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 7 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 9 | home-credit-default-risk | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48570 | 0.91924 |
| 10 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 11 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 12 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.00271 | +0.00000 |
| 2 | – | 8 | paired | -0.01131 | +0.00020 |
| 3 | – | 6 | paired | -0.01202 | -0.00011 |
| 4 | – | 8 | paired | -0.00328 | +0.00000 |
| 7 | – | 8 | paired | -0.01131 | +0.00020 |
| 9 | – | 6 | paired | -0.00529 | -0.00015 |
| 10 | – | 5 | paired | -0.01123 | -0.00007 |
| 11 | – | 5 | paired | -0.01123 | -0.00007 |
| 12 | – | 6 | paired | -0.01202 | -0.00011 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.00376 | -0.00005 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.8947 | 1.1135 | – | 29224960 | – |
| 2 | – | – | 3.0978 | 0.9783 | – | 8728576 | – |
| 3 | – | – | 2.5535 | 0.7081 | – | 5844992 | – |
| 4 | – | – | 3.7940 | 1.1023 | – | 22757376 | – |
| 5 | – | – | 12.0610 | 1.3521 | – | – | – |
| 6 | – | – | 22.5591 | 1.0467 | – | – | – |
| 7 | – | – | 2.5378 | 0.8186 | – | 6668288 | – |
| 8 | – | – | 24.3732 | 1.2204 | – | – | – |
| 9 | – | – | 3.4887 | 0.9378 | – | 32591872 | – |
| 10 | – | – | 2.3823 | 0.8858 | – | 5861376 | – |
| 11 | – | – | 3.1683 | 0.8882 | – | 6778880 | – |
| 12 | – | – | 3.5131 | 0.6221 | – | 6488064 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
