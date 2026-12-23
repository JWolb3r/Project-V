# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82597 | 0.83618 |
| 2 | unsw-nb15-binary | logistic | 42 | central | identity / 1 | 0.86740 | 0.87664 |
| 3 | unsw-nb15-binary | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82691 | 0.83824 |
| 4 | unsw-nb15-binary | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87822 | 0.88962 |
| 5 | unsw-nb15-binary | logistic | 456 | central | identity / 1 | 0.86778 | 0.87696 |
| 6 | unsw-nb15-binary | logistic | 123 | central | identity / 1 | 0.86759 | 0.87678 |
| 7 | unsw-nb15-binary | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87920 | 0.88966 |
| 8 | unsw-nb15-binary | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.82220 | 0.83183 |
| 9 | unsw-nb15-binary | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.87819 | 0.88966 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.04181 | -0.04078 |
| 3 | – | 6 | paired | -0.04068 | -0.03854 |
| 4 | – | 2 | paired | +0.01083 | +0.01297 |
| 7 | – | 6 | paired | +0.01161 | +0.01288 |
| 8 | – | 2 | paired | -0.04520 | -0.04481 |
| 9 | – | 5 | paired | +0.01041 | +0.01270 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01095 | +0.01285 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.04256 | -0.04138 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 5.4333 | 1.5327 | – | 24403968 | – |
| 2 | – | – | 12.5822 | 2.9481 | – | – | – |
| 3 | – | – | 5.8207 | 1.6678 | – | 24821760 | – |
| 4 | – | – | 1.0663 | 0.6545 | – | 3645440 | – |
| 5 | – | – | 7.7606 | 1.9050 | – | – | – |
| 6 | – | – | 11.8110 | 2.0850 | – | – | – |
| 7 | – | – | 1.2659 | 0.8595 | – | 4096000 | – |
| 8 | – | – | 5.2720 | 1.3448 | – | 25681920 | – |
| 9 | – | – | 1.5265 | 1.1115 | – | 3358720 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
