# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49247 | 0.88345 |
| 2 | bank-marketing | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61159 | 0.89174 |
| 3 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 4 | bank-marketing | logistic | 456 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61095 | 0.89207 |
| 5 | bank-marketing | logistic | 42 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47503 | 0.88179 |
| 6 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 7 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 8 | bank-marketing | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49376 | 0.88433 |
| 9 | bank-marketing | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.49075 | 0.88345 |
| 10 | bank-marketing | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47271 | 0.88311 |
| 11 | bank-marketing | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50215 | 0.88422 |
| 12 | bank-marketing | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.50594 | 0.88367 |
| 13 | bank-marketing | logistic | 456 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 14 | bank-marketing | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.61029 | 0.89196 |
| 15 | bank-marketing | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.47084 | 0.88311 |
| 16 | bank-marketing | logistic | 42 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.48195 | 0.88345 |
| 17 | bank-marketing | logistic | 123 | party_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 18 | bank-marketing | logistic | 123 | label_holder_local | RANDOM / 5 / encoded_column / UNCONTROLLED | 0.51244 | 0.88256 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.11383 | -0.00741 |
| 2 | – | 7 | paired | +0.00691 | +0.00088 |
| 4 | – | 6 | paired | +0.02074 | +0.00321 |
| 5 | – | 7 | paired | -0.12966 | -0.00907 |
| 8 | – | 6 | paired | -0.09645 | -0.00453 |
| 9 | – | 6 | paired | -0.09946 | -0.00542 |
| 10 | – | 7 | paired | -0.13198 | -0.00774 |
| 11 | – | 7 | paired | -0.10254 | -0.00663 |
| 12 | – | 6 | paired | -0.08427 | -0.00520 |
| 13 | – | 6 | paired | -0.12127 | -0.00586 |
| 14 | – | 3 | paired | +0.00399 | +0.00111 |
| 15 | – | 3 | paired | -0.13545 | -0.00774 |
| 16 | – | 7 | paired | -0.12274 | -0.00741 |
| 17 | – | 3 | paired | -0.13736 | -0.00785 |
| 18 | – | 3 | paired | -0.09386 | -0.00829 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06759 | -0.00472 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07075 | -0.00394 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11922 | -0.00686 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11212 | -0.00634 |
| logistic | party_local | central | RANDOM / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07606 | -0.00413 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0902 | 0.0363 | – | 143360 | – |
| 2 | – | – | 0.0832 | 0.0449 | – | 929792 | – |
| 3 | – | – | 0.3143 | 0.0691 | – | – | – |
| 4 | – | – | 0.0761 | 0.0350 | – | 6311936 | – |
| 5 | – | – | 0.0742 | 0.0309 | – | 5718016 | – |
| 6 | – | – | 0.2830 | 0.0696 | – | – | – |
| 7 | – | – | 0.3505 | 0.0781 | – | – | – |
| 8 | – | – | 0.0924 | 0.0346 | – | 643072 | – |
| 9 | – | – | 0.0834 | 0.0335 | – | 1118208 | – |
| 10 | – | – | 0.1460 | 0.0350 | – | 1470464 | – |
| 11 | – | – | 0.0602 | 0.0293 | – | 114688 | – |
| 12 | – | – | 0.0989 | 0.0402 | – | 372736 | – |
| 13 | – | – | 0.0949 | 0.0352 | – | 200704 | – |
| 14 | – | – | 0.0670 | 0.0312 | – | 532480 | – |
| 15 | – | – | 0.0768 | 0.0396 | – | 1503232 | – |
| 16 | – | – | 0.0575 | 0.0315 | – | 847872 | – |
| 17 | – | – | 0.0765 | 0.0314 | – | 131072 | – |
| 18 | – | – | 0.0809 | 0.0420 | – | 5419008 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
