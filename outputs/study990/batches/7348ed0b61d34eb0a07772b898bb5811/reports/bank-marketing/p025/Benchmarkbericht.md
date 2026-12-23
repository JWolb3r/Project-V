# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 2 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.48901 | 0.88345 |
| 3 | bank-marketing | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49451 | 0.88411 |
| 4 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49003 | 0.88378 |
| 5 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 6 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 7 | bank-marketing | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49800 | 0.88267 |
| 8 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60469 | 0.89085 |
| 9 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49566 | 0.88300 |
| 10 | bank-marketing | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.61318 | 0.89218 |
| 11 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 12 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.60312 | 0.89229 |
| 13 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49527 | 0.88223 |
| 14 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47171 | 0.88289 |
| 15 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 16 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.49771 | 0.88212 |
| 17 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.47833 | 0.88345 |
| 18 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.50245 | 0.88477 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 6 | paired | -0.11567 | -0.00741 |
| 3 | – | 6 | paired | -0.11018 | -0.00675 |
| 4 | – | 1 | paired | -0.11626 | -0.00708 |
| 7 | – | 5 | paired | -0.09220 | -0.00619 |
| 8 | – | 5 | paired | +0.01448 | +0.00199 |
| 9 | – | 6 | paired | -0.10903 | -0.00785 |
| 10 | – | 1 | paired | +0.00688 | +0.00133 |
| 11 | – | 5 | paired | -0.12127 | -0.00586 |
| 12 | – | 6 | paired | -0.00157 | +0.00144 |
| 13 | – | 1 | paired | -0.11103 | -0.00863 |
| 14 | – | 6 | paired | -0.13298 | -0.00796 |
| 15 | – | 1 | paired | -0.13736 | -0.00785 |
| 16 | – | 1 | paired | -0.10858 | -0.00874 |
| 17 | – | 5 | paired | -0.11187 | -0.00542 |
| 18 | – | 5 | paired | -0.08775 | -0.00409 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.07730 | -0.00457 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12094 | -0.00752 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.11460 | -0.00663 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06517 | -0.00387 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06678 | -0.00376 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.3408 | 0.0579 | – | – | – |
| 2 | – | – | 0.0881 | 0.0394 | – | 1323008 | – |
| 3 | – | – | 0.0755 | 0.0393 | – | 5365760 | – |
| 4 | – | – | 0.1069 | 0.0409 | – | 1077248 | – |
| 5 | – | – | 0.2888 | 0.0791 | – | – | – |
| 6 | – | – | 0.3251 | 0.0835 | – | – | – |
| 7 | – | – | 0.1217 | 0.0401 | – | 6656000 | – |
| 8 | – | – | 0.0691 | 0.0427 | – | 1810432 | – |
| 9 | – | – | 0.0926 | 0.0447 | – | 749568 | – |
| 10 | – | – | 0.0802 | 0.0754 | – | 5513216 | – |
| 11 | – | – | 0.0882 | 0.0441 | – | 1191936 | – |
| 12 | – | – | 0.0958 | 0.0403 | – | 552960 | – |
| 13 | – | – | 0.1005 | 0.0393 | – | 2011136 | – |
| 14 | – | – | 0.0850 | 0.0372 | – | 237568 | – |
| 15 | – | – | 0.0940 | 0.0569 | – | 421888 | – |
| 16 | – | – | 0.0842 | 0.0415 | – | 913408 | – |
| 17 | – | – | 0.1413 | 0.0344 | – | 401408 | – |
| 18 | – | – | 0.0800 | 0.0399 | – | 438272 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
