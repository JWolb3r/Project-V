# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 2 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47174 | 0.88300 |
| 3 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 4 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 5 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.47171 | 0.88289 |
| 6 | bank-marketing | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.50843 | 0.88378 |
| 7 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.58950 | 0.89030 |
| 8 | bank-marketing | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.60149 | 0.89185 |
| 9 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.52905 | 0.88267 |
| 10 | bank-marketing | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 11 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.52576 | 0.88422 |
| 12 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.59857 | 0.89174 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.13295 | -0.00785 |
| 5 | – | 3 | paired | -0.11850 | -0.00597 |
| 6 | – | 3 | paired | -0.08178 | -0.00509 |
| 7 | – | 3 | paired | -0.00071 | +0.00144 |
| 8 | – | 4 | paired | -0.00320 | +0.00100 |
| 9 | – | 1 | paired | -0.07725 | -0.00818 |
| 10 | – | 1 | paired | -0.13736 | -0.00785 |
| 11 | – | 4 | paired | -0.07892 | -0.00663 |
| 12 | – | 1 | paired | -0.00773 | +0.00088 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02912 | -0.00144 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10956 | -0.00734 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07411 | -0.00398 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.2989 | 0.0712 | – | – | – |
| 2 | – | – | 0.0847 | 0.0283 | – | 155648 | – |
| 3 | – | – | 0.2614 | 0.0599 | – | – | – |
| 4 | – | – | 0.3287 | 0.0730 | – | – | – |
| 5 | – | – | 0.0765 | 0.0336 | – | 2015232 | – |
| 6 | – | – | 0.0771 | 0.0310 | – | 6594560 | – |
| 7 | – | – | 0.0802 | 0.0346 | – | 81920 | – |
| 8 | – | – | 0.0862 | 0.0271 | – | 5414912 | – |
| 9 | – | – | 0.1109 | 0.0285 | – | 2187264 | – |
| 10 | – | – | 0.0725 | 0.0298 | – | 6647808 | – |
| 11 | – | – | 0.0839 | 0.0311 | – | 716800 | – |
| 12 | – | – | 0.0698 | 0.0315 | – | 94208 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
