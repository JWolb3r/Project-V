# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.54394 | 0.88289 |
| 2 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 3 | bank-marketing | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60286 | 0.89207 |
| 4 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 5 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 6 | bank-marketing | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.52002 | 0.88356 |
| 7 | bank-marketing | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.60492 | 0.89196 |
| 8 | bank-marketing | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.53607 | 0.88433 |
| 9 | bank-marketing | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.61149 | 0.89251 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 2 | paired | -0.06236 | -0.00796 |
| 3 | – | 5 | paired | -0.00183 | +0.00122 |
| 6 | – | 4 | paired | -0.07018 | -0.00531 |
| 7 | – | 4 | paired | +0.01472 | +0.00310 |
| 8 | – | 5 | paired | -0.06862 | -0.00652 |
| 9 | – | 2 | paired | +0.00519 | +0.00166 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04454 | -0.00339 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.01649 | -0.00122 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1265 | 0.0333 | – | 5386240 | – |
| 2 | – | – | 0.2259 | 0.0484 | – | – | – |
| 3 | – | – | 0.0881 | 0.0309 | – | 5709824 | – |
| 4 | – | – | 0.2484 | 0.1052 | – | – | – |
| 5 | – | – | 0.2847 | 0.0623 | – | – | – |
| 6 | – | – | 0.1966 | 0.0314 | – | 958464 | – |
| 7 | – | – | 0.0996 | 0.0345 | – | 6074368 | – |
| 8 | – | – | 0.1052 | 0.0327 | – | 1064960 | – |
| 9 | – | – | 0.0816 | 0.0303 | – | 733184 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
