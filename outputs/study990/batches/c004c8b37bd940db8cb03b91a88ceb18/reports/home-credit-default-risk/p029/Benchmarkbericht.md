# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 3 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 4 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 5 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 6 | home-credit-default-risk | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48814 | 0.91952 |
| 7 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 8 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 9 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 10 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 11 | home-credit-default-risk | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48871 | 0.91947 |
| 12 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 13 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 14 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 15 | home-credit-default-risk | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48391 | 0.91917 |
| 16 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 17 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |
| 18 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.01202 | -0.00011 |
| 2 | – | 7 | paired | -0.01202 | -0.00011 |
| 3 | – | 5 | paired | -0.01123 | -0.00007 |
| 4 | – | 7 | paired | -0.01202 | -0.00011 |
| 6 | – | 5 | paired | -0.00206 | +0.00018 |
| 9 | – | 7 | paired | -0.01202 | -0.00011 |
| 10 | – | 8 | paired | -0.01131 | +0.00020 |
| 11 | – | 7 | paired | -0.00228 | +0.00008 |
| 12 | – | 8 | paired | -0.01131 | +0.00020 |
| 13 | – | 5 | paired | -0.01123 | -0.00007 |
| 14 | – | 5 | paired | -0.01123 | -0.00007 |
| 15 | – | 8 | paired | -0.00637 | +0.00010 |
| 16 | – | 8 | paired | -0.01131 | +0.00020 |
| 17 | – | 5 | paired | -0.01123 | -0.00007 |
| 18 | – | 8 | paired | -0.01131 | +0.00020 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.00357 | +0.00012 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.9949 | 0.7916 | – | 9281536 | – |
| 2 | – | – | 1.9161 | 0.7463 | – | 7090176 | – |
| 3 | – | – | 1.5867 | 0.6849 | – | 6017024 | – |
| 4 | – | – | 1.8759 | 0.7343 | – | 5701632 | – |
| 5 | – | – | 12.3592 | 1.0801 | – | – | – |
| 6 | – | – | 2.3490 | 0.7787 | – | 32710656 | – |
| 7 | – | – | 21.2767 | 1.0264 | – | – | – |
| 8 | – | – | 20.2036 | 1.1434 | – | – | – |
| 9 | – | – | 1.4928 | 0.8054 | – | 5730304 | – |
| 10 | – | – | 1.9819 | 0.8387 | – | 8613888 | – |
| 11 | – | – | 1.9172 | 0.6831 | – | 25915392 | – |
| 12 | – | – | 1.9127 | 0.8393 | – | 9105408 | – |
| 13 | – | – | 1.7658 | 0.9813 | – | 5701632 | – |
| 14 | – | – | 2.0658 | 0.6873 | – | 5701632 | – |
| 15 | – | – | 1.8056 | 0.6593 | – | 22056960 | – |
| 16 | – | – | 3.1014 | 0.8011 | – | 8306688 | – |
| 17 | – | – | 1.7023 | 0.6634 | – | 6225920 | – |
| 18 | – | – | 2.3248 | 0.7903 | – | 7581696 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
