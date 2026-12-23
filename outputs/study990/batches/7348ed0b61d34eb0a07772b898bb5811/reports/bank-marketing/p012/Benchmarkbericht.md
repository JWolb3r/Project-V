# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.50281 | 0.88245 |
| 2 | bank-marketing | logistic | 42 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47246 | 0.88234 |
| 3 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 4 | bank-marketing | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.46893 | 0.88300 |
| 5 | bank-marketing | logistic | 123 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.53635 | 0.88289 |
| 6 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 7 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 8 | bank-marketing | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.51778 | 0.88134 |
| 9 | bank-marketing | logistic | 42 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.60136 | 0.89174 |
| 10 | bank-marketing | logistic | 123 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61149 | 0.89251 |
| 11 | bank-marketing | logistic | 456 | label_holder_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.47171 | 0.88289 |
| 12 | bank-marketing | logistic | 456 | party_local | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 0.61028 | 0.89152 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.08739 | -0.00641 |
| 2 | – | 7 | paired | -0.13222 | -0.00851 |
| 4 | – | 3 | paired | -0.13736 | -0.00785 |
| 5 | – | 3 | paired | -0.06995 | -0.00796 |
| 8 | – | 7 | paired | -0.08690 | -0.00951 |
| 9 | – | 7 | paired | -0.00333 | +0.00088 |
| 10 | – | 3 | paired | +0.00519 | +0.00166 |
| 11 | – | 6 | paired | -0.11850 | -0.00597 |
| 12 | – | 6 | paired | +0.02007 | +0.00265 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08184 | -0.00428 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04559 | -0.00494 |
| logistic | party_local | central | RANDOM / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07603 | -0.00446 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1137 | 0.0289 | – | 700416 | – |
| 2 | – | – | 0.0648 | 0.0239 | – | 5791744 | – |
| 3 | – | – | 0.3559 | 0.0538 | – | – | – |
| 4 | – | – | 0.0778 | 0.0305 | – | 1548288 | – |
| 5 | – | – | 0.1221 | 0.0389 | – | 512000 | – |
| 6 | – | – | 0.3832 | 0.0708 | – | – | – |
| 7 | – | – | 0.2743 | 0.0607 | – | – | – |
| 8 | – | – | 0.1106 | 0.0303 | – | 1605632 | – |
| 9 | – | – | 0.0740 | 0.0296 | – | 290816 | – |
| 10 | – | – | 0.0801 | 0.0293 | – | 7086080 | – |
| 11 | – | – | 0.0983 | 0.0275 | – | 7094272 | – |
| 12 | – | – | 0.0935 | 0.0318 | – | 1736704 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
