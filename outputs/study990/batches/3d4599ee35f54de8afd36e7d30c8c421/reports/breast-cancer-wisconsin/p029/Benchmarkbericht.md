# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | breast-cancer-wisconsin | logistic | 456 | central | identity / 1 | 0.98115 | 0.98246 |
| 2 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87686 | 0.88596 |
| 3 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88896 | 0.89474 |
| 4 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93221 | 0.93860 |
| 5 | breast-cancer-wisconsin | logistic | 42 | central | identity / 1 | 0.99053 | 0.99123 |
| 6 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.80743 | 0.82456 |
| 7 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87686 | 0.88596 |
| 8 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94154 | 0.94737 |
| 9 | breast-cancer-wisconsin | logistic | 123 | central | identity / 1 | 0.98096 | 0.98246 |
| 10 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.94287 | 0.94737 |
| 11 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.87807 | 0.88596 |
| 12 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88690 | 0.89474 |
| 13 | breast-cancer-wisconsin | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.92532 | 0.92982 |
| 14 | breast-cancer-wisconsin | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.88446 | 0.89474 |
| 15 | breast-cancer-wisconsin | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.89347 | 0.90351 |
| 16 | breast-cancer-wisconsin | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 17 | breast-cancer-wisconsin | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.96149 | 0.96491 |
| 18 | breast-cancer-wisconsin | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.93435 | 0.93860 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 9 | paired | -0.10410 | -0.09649 |
| 3 | – | 5 | paired | -0.10157 | -0.09649 |
| 4 | – | 5 | paired | -0.05832 | -0.05263 |
| 6 | – | 9 | paired | -0.17352 | -0.15789 |
| 7 | – | 1 | paired | -0.10429 | -0.09649 |
| 8 | – | 5 | paired | -0.04899 | -0.04386 |
| 10 | – | 1 | paired | -0.03828 | -0.03509 |
| 11 | – | 9 | paired | -0.10288 | -0.09649 |
| 12 | – | 1 | paired | -0.09425 | -0.08772 |
| 13 | – | 9 | paired | -0.05564 | -0.05263 |
| 14 | – | 5 | paired | -0.10607 | -0.09649 |
| 15 | – | 1 | paired | -0.08768 | -0.07895 |
| 16 | – | 9 | paired | -0.01947 | -0.01754 |
| 17 | – | 5 | paired | -0.02904 | -0.02632 |
| 18 | – | 1 | paired | -0.04680 | -0.04386 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.05423 | -0.04971 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.12646 | -0.11696 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.09928 | -0.09064 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.04383 | -0.04094 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.06650 | -0.06140 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0047 | 0.0026 | – | – | – |
| 2 | – | – | 0.0270 | 0.0030 | – | 16384 | – |
| 3 | – | – | 0.0277 | 0.0030 | – | 16384 | – |
| 4 | – | – | 0.0313 | 0.0030 | – | 32768 | – |
| 5 | – | – | 0.0066 | 0.0027 | – | – | – |
| 6 | – | – | 0.0339 | 0.0031 | – | 16384 | – |
| 7 | – | – | 0.0434 | 0.0029 | – | 16384 | – |
| 8 | – | – | 0.0344 | 0.0033 | – | 20480 | – |
| 9 | – | – | 0.0046 | 0.0021 | – | – | – |
| 10 | – | – | 0.0287 | 0.0030 | – | 16384 | – |
| 11 | – | – | 0.0500 | 0.0031 | – | 16384 | – |
| 12 | – | – | 0.0381 | 0.0031 | – | 16384 | – |
| 13 | – | – | 0.0268 | 0.0031 | – | 20480 | – |
| 14 | – | – | 0.0303 | 0.0029 | – | 16384 | – |
| 15 | – | – | 0.0254 | 0.0029 | – | 16384 | – |
| 16 | – | – | 0.0451 | 0.0031 | – | 0 | – |
| 17 | – | – | 0.0309 | 0.0031 | – | 286720 | – |
| 18 | – | – | 0.0305 | 0.0031 | – | 24576 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
