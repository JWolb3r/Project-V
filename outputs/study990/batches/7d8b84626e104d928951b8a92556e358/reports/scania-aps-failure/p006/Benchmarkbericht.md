# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86118 | 0.98875 |
| 2 | scania-aps-failure | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84970 | 0.98800 |
| 3 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84869 | 0.98794 |
| 4 | scania-aps-failure | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.83519 | 0.98700 |
| 5 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 6 | scania-aps-failure | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.86483 | 0.98906 |
| 7 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 8 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 9 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 0.84375 | 0.98738 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.02362 | -0.00150 |
| 2 | – | 5 | paired | -0.02745 | -0.00175 |
| 3 | – | 8 | paired | -0.02985 | -0.00181 |
| 4 | – | 7 | paired | -0.04960 | -0.00325 |
| 6 | – | 8 | paired | -0.01371 | -0.00069 |
| 9 | – | 5 | paired | -0.03340 | -0.00238 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.02896 | -0.00190 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03025 | -0.00190 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 1.3113 | 0.1392 | – | 5644288 | – |
| 2 | – | – | 0.8553 | 0.1299 | – | 25423872 | – |
| 3 | – | – | 1.2051 | 0.1307 | – | 4816896 | – |
| 4 | – | – | 1.1222 | 0.1803 | – | 23568384 | – |
| 5 | – | – | 4.5773 | 0.2549 | – | – | – |
| 6 | – | – | 1.0670 | 0.1303 | – | 23552000 | – |
| 7 | – | – | 4.6202 | 0.2289 | – | – | – |
| 8 | – | – | 3.3160 | 0.3745 | – | – | – |
| 9 | – | – | 1.0068 | 0.1419 | – | 4128768 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
