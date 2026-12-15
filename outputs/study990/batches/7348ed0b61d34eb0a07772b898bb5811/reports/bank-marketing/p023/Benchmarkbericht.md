# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61185 | 0.89152 |
| 2 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 3 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 4 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 6 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 7 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 8 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 9 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 10 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46984 | 0.88289 |
| 11 | bank-marketing | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60602 | 0.89152 |
| 12 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.49327 | 0.88334 |
| 13 | bank-marketing | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 14 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61332 | 0.89229 |
| 15 | bank-marketing | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47676 | 0.88157 |
| 16 | bank-marketing | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.46893 | 0.88300 |
| 17 | bank-marketing | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.47434 | 0.88245 |
| 18 | bank-marketing | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51455 | 0.88223 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | +0.02164 | +0.00265 |
| 3 | – | 6 | paired | -0.13575 | -0.00785 |
| 4 | – | 5 | paired | -0.12127 | -0.00586 |
| 7 | – | 2 | paired | -0.13736 | -0.00785 |
| 8 | – | 6 | paired | -0.13575 | -0.00785 |
| 9 | – | 2 | paired | -0.13736 | -0.00785 |
| 10 | – | 6 | paired | -0.13485 | -0.00796 |
| 11 | – | 6 | paired | +0.00133 | +0.00066 |
| 12 | – | 5 | paired | -0.09693 | -0.00553 |
| 13 | – | 5 | paired | -0.12127 | -0.00586 |
| 14 | – | 2 | paired | +0.00702 | +0.00144 |
| 15 | – | 2 | paired | -0.12954 | -0.00929 |
| 16 | – | 6 | paired | -0.13575 | -0.00785 |
| 17 | – | 5 | paired | -0.11587 | -0.00641 |
| 18 | – | 2 | paired | -0.09175 | -0.00863 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13146 | -0.00719 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08333 | -0.00409 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08136 | -0.00501 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06832 | -0.00464 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.12335 | -0.00708 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0819 | 0.0349 | – | 126976 | – |
| 2 | – | – | 0.2883 | 0.0537 | – | – | – |
| 3 | – | – | 0.1121 | 0.0292 | – | 1671168 | – |
| 4 | – | – | 0.0672 | 0.0351 | – | 1679360 | – |
| 5 | – | – | 0.3334 | 0.0701 | – | – | – |
| 6 | – | – | 0.2699 | 0.0779 | – | – | – |
| 7 | – | – | 0.0638 | 0.0327 | – | 1626112 | – |
| 8 | – | – | 0.0727 | 0.0251 | – | 90112 | – |
| 9 | – | – | 0.0912 | 0.0305 | – | 888832 | – |
| 10 | – | – | 0.0772 | 0.0389 | – | 106496 | – |
| 11 | – | – | 0.0664 | 0.0252 | – | 5513216 | – |
| 12 | – | – | 0.1109 | 0.0357 | – | 1335296 | – |
| 13 | – | – | 0.0747 | 0.0349 | – | 331776 | – |
| 14 | – | – | 0.0941 | 0.0392 | – | 1286144 | – |
| 15 | – | – | 0.0710 | 0.0267 | – | 5881856 | – |
| 16 | – | – | 0.0799 | 0.0288 | – | 499712 | – |
| 17 | – | – | 0.1078 | 0.0320 | – | 6975488 | – |
| 18 | – | – | 0.0945 | 0.0342 | – | 1355776 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
