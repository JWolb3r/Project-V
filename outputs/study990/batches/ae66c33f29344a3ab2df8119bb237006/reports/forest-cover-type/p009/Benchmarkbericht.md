# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 3 | forest-cover-type | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.26438 | 0.57228 |
| 4 | forest-cover-type | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.28139 | 0.57217 |
| 5 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 6 | forest-cover-type | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.48997 | 0.71698 |
| 7 | forest-cover-type | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.27023 | 0.54493 |
| 8 | forest-cover-type | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.49535 | 0.70589 |
| 9 | forest-cover-type | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 0.51218 | 0.71856 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 5 | paired | -0.26565 | -0.15408 |
| 4 | – | 1 | paired | -0.25524 | -0.15192 |
| 6 | – | 5 | paired | -0.04005 | -0.00939 |
| 7 | – | 2 | paired | -0.26498 | -0.17962 |
| 8 | – | 1 | paired | -0.04128 | -0.01820 |
| 9 | – | 2 | paired | -0.02303 | -0.00598 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.03478 | -0.01119 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / encoded_column / CONCENTRATED | 3/3 | -0.26195 | -0.16187 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 50.6216 | 0.7939 | – | – | – |
| 2 | – | – | 49.5225 | 0.9608 | – | – | – |
| 3 | – | – | 14.6610 | 0.7429 | – | 14807040 | – |
| 4 | – | – | 14.4551 | 0.9614 | – | 14397440 | – |
| 5 | – | – | 42.4546 | 1.1124 | – | – | – |
| 6 | – | – | 25.7254 | 0.9884 | – | 20238336 | – |
| 7 | – | – | 11.8668 | 0.8308 | – | 14782464 | – |
| 8 | – | – | 27.9562 | 0.9525 | – | 24715264 | – |
| 9 | – | – | 29.6399 | 0.7053 | – | 21524480 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
