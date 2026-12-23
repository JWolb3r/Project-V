# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34626 | 0.56885 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30376 | 0.54691 |
| 3 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31174 | 0.55417 |
| 4 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31297 | 0.55259 |
| 5 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 6 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30038 | 0.54492 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.28046 | 0.54194 |
| 8 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 9 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31005 | 0.55343 |
| 10 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30791 | 0.54810 |
| 11 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.29448 | 0.54530 |
| 12 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33964 | 0.56685 |
| 13 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31411 | 0.54919 |
| 14 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.35774 | 0.57298 |
| 15 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31714 | 0.55535 |
| 16 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30738 | 0.54746 |
| 17 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 18 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27708 | 0.54540 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.05333 | -0.01654 |
| 2 | – | 5 | paired | -0.09596 | -0.03702 |
| 3 | – | 8 | paired | -0.08785 | -0.03122 |
| 4 | – | 5 | paired | -0.08676 | -0.03134 |
| 6 | – | 8 | paired | -0.09920 | -0.04047 |
| 7 | – | 8 | paired | -0.11912 | -0.04345 |
| 9 | – | 5 | paired | -0.08967 | -0.03050 |
| 10 | – | 8 | paired | -0.09167 | -0.03729 |
| 11 | – | 17 | paired | -0.10439 | -0.04030 |
| 12 | – | 5 | paired | -0.06009 | -0.01708 |
| 13 | – | 17 | paired | -0.08476 | -0.03641 |
| 14 | – | 17 | paired | -0.04113 | -0.01261 |
| 15 | – | 17 | paired | -0.08173 | -0.03025 |
| 16 | – | 5 | paired | -0.09235 | -0.03647 |
| 18 | – | 17 | paired | -0.12179 | -0.04020 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08642 | -0.03066 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09734 | -0.03820 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10445 | -0.03905 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06040 | -0.02016 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08799 | -0.03231 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.3706 | 0.5520 | – | 99495936 | – |
| 2 | – | – | 7.4375 | 0.5528 | – | 28102656 | – |
| 3 | – | – | 9.5532 | 0.4418 | – | 25366528 | – |
| 4 | – | – | 7.9705 | 0.4747 | – | 88215552 | – |
| 5 | – | – | 104.8776 | 1.0001 | – | – | – |
| 6 | – | – | 6.3473 | 0.4016 | – | 28110848 | – |
| 7 | – | – | 7.8714 | 0.4083 | – | 31023104 | – |
| 8 | – | – | 105.7842 | 0.6020 | – | – | – |
| 9 | – | – | 9.1400 | 0.4576 | – | 28663808 | – |
| 10 | – | – | 8.1572 | 0.3733 | – | 29081600 | – |
| 11 | – | – | 4.7682 | 0.4511 | – | 30769152 | – |
| 12 | – | – | 7.4844 | 0.4445 | – | 28942336 | – |
| 13 | – | – | 9.5078 | 0.3940 | – | 30941184 | – |
| 14 | – | – | 6.0257 | 0.5507 | – | 94064640 | – |
| 15 | – | – | 10.3495 | 0.4537 | – | 30916608 | – |
| 16 | – | – | 8.8593 | 0.4607 | – | 29425664 | – |
| 17 | – | – | 113.7885 | 0.6911 | – | – | – |
| 18 | – | – | 9.5106 | 0.4275 | – | 30748672 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
