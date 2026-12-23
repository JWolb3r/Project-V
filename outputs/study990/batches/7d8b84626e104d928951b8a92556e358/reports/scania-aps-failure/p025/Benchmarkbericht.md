# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79742 | 0.98475 |
| 2 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82021 | 0.98625 |
| 3 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82244 | 0.98625 |
| 4 | scania-aps-failure | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77898 | 0.98400 |
| 5 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80216 | 0.98525 |
| 6 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81283 | 0.98600 |
| 7 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 8 | scania-aps-failure | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80303 | 0.98513 |
| 9 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80729 | 0.98556 |
| 10 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81712 | 0.98575 |
| 11 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81685 | 0.98613 |
| 12 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77331 | 0.98356 |
| 13 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79143 | 0.98450 |
| 14 | scania-aps-failure | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.74144 | 0.98169 |
| 15 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78943 | 0.98425 |
| 16 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 17 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.75388 | 0.98269 |
| 18 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.07973 | -0.00500 |
| 2 | – | 18 | paired | -0.05833 | -0.00350 |
| 3 | – | 7 | paired | -0.05470 | -0.00350 |
| 4 | – | 18 | paired | -0.09956 | -0.00575 |
| 5 | – | 18 | paired | -0.07638 | -0.00450 |
| 6 | – | 16 | paired | -0.07197 | -0.00425 |
| 8 | – | 16 | paired | -0.08177 | -0.00512 |
| 9 | – | 7 | paired | -0.06986 | -0.00419 |
| 10 | – | 16 | paired | -0.06767 | -0.00450 |
| 11 | – | 7 | paired | -0.06030 | -0.00362 |
| 12 | – | 18 | paired | -0.10523 | -0.00619 |
| 13 | – | 16 | paired | -0.09336 | -0.00575 |
| 14 | – | 7 | paired | -0.13571 | -0.00806 |
| 15 | – | 18 | paired | -0.08911 | -0.00550 |
| 17 | – | 16 | paired | -0.13091 | -0.00756 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10568 | -0.00631 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06812 | -0.00421 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08027 | -0.00492 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07385 | -0.00448 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09695 | -0.00575 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3023 | 0.0891 | – | 4861952 | – |
| 2 | – | – | 0.3113 | 0.0653 | – | 5140480 | – |
| 3 | – | – | 0.3472 | 0.0800 | – | 5414912 | – |
| 4 | – | – | 0.3438 | 0.0757 | – | 23072768 | – |
| 5 | – | – | 0.3005 | 0.0810 | – | 5447680 | – |
| 6 | – | – | 0.3075 | 0.0791 | – | 4481024 | – |
| 7 | – | – | 5.1057 | 0.2960 | – | – | – |
| 8 | – | – | 0.2787 | 0.1229 | – | 20721664 | – |
| 9 | – | – | 0.2986 | 0.0768 | – | 4255744 | – |
| 10 | – | – | 0.3253 | 0.1046 | – | 3497984 | – |
| 11 | – | – | 0.2838 | 0.0670 | – | 4255744 | – |
| 12 | – | – | 0.3325 | 0.0691 | – | 5476352 | – |
| 13 | – | – | 0.3344 | 0.0686 | – | 2641920 | – |
| 14 | – | – | 0.3150 | 0.0792 | – | 22745088 | – |
| 15 | – | – | 0.3221 | 0.0745 | – | 5595136 | – |
| 16 | – | – | 4.5542 | 0.2586 | – | – | – |
| 17 | – | – | 0.2855 | 0.0758 | – | 4063232 | – |
| 18 | – | – | 4.0581 | 0.3210 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
