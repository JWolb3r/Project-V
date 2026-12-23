# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.74147 | 0.98256 |
| 2 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.80779 | 0.98606 |
| 3 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 4 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.81716 | 0.98650 |
| 5 | scania-aps-failure | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.81456 | 0.98606 |
| 6 | scania-aps-failure | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.80208 | 0.98562 |
| 7 | scania-aps-failure | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82674 | 0.98638 |
| 8 | scania-aps-failure | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82568 | 0.98625 |
| 9 | scania-aps-failure | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.81123 | 0.98581 |
| 10 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 11 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 12 | scania-aps-failure | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.82994 | 0.98669 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 10 | paired | -0.14333 | -0.00769 |
| 2 | – | 3 | paired | -0.06936 | -0.00369 |
| 4 | – | 11 | paired | -0.06138 | -0.00325 |
| 5 | – | 11 | paired | -0.06399 | -0.00369 |
| 6 | – | 3 | paired | -0.07507 | -0.00413 |
| 7 | – | 3 | paired | -0.05041 | -0.00338 |
| 8 | – | 11 | paired | -0.05286 | -0.00350 |
| 9 | – | 10 | paired | -0.07356 | -0.00444 |
| 12 | – | 10 | paired | -0.05485 | -0.00356 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.05271 | -0.00348 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06897 | -0.00394 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.09326 | -0.00502 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.6718 | 0.1850 | – | 5345280 | – |
| 2 | – | – | 0.6955 | 0.1246 | – | 3305472 | – |
| 3 | – | – | 4.1675 | 0.3675 | – | – | – |
| 4 | – | – | 0.6318 | 0.1221 | – | 5218304 | – |
| 5 | – | – | 1.0815 | 0.2785 | – | 5079040 | – |
| 6 | – | – | 0.6596 | 0.1241 | – | 4460544 | – |
| 7 | – | – | 1.4182 | 0.1085 | – | 24895488 | – |
| 8 | – | – | 0.8315 | 0.1484 | – | 23203840 | – |
| 9 | – | – | 0.8106 | 0.1509 | – | 4628480 | – |
| 10 | – | – | 4.3529 | 0.2844 | – | – | – |
| 11 | – | – | 4.4585 | 0.2825 | – | – | – |
| 12 | – | – | 0.9366 | 0.1281 | – | 23629824 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
