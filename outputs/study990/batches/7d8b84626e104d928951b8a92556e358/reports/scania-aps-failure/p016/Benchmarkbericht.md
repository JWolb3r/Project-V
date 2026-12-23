# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83319 | 0.98706 |
| 2 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84078 | 0.98725 |
| 3 | scania-aps-failure | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84470 | 0.98775 |
| 4 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 5 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.80614 | 0.98550 |
| 6 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84343 | 0.98787 |
| 7 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.82992 | 0.98662 |
| 8 | scania-aps-failure | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.84582 | 0.98787 |
| 9 | scania-aps-failure | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.83692 | 0.98731 |
| 10 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.81218 | 0.98550 |
| 11 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 12 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 11 | paired | -0.05160 | -0.00319 |
| 2 | – | 11 | paired | -0.04401 | -0.00300 |
| 3 | – | 12 | paired | -0.03384 | -0.00200 |
| 5 | – | 4 | paired | -0.07101 | -0.00425 |
| 6 | – | 12 | paired | -0.03511 | -0.00188 |
| 7 | – | 12 | paired | -0.04862 | -0.00313 |
| 8 | – | 4 | paired | -0.03133 | -0.00188 |
| 9 | – | 11 | paired | -0.04787 | -0.00294 |
| 10 | – | 4 | paired | -0.06497 | -0.00425 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05506 | -0.00352 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05004 | -0.00304 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.03768 | -0.00227 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9602 | 0.1740 | – | 5001216 | – |
| 2 | – | – | 0.7558 | 0.1954 | – | 4775936 | – |
| 3 | – | – | 0.4791 | 0.1058 | – | 23859200 | – |
| 4 | – | – | 4.0738 | 0.3831 | – | – | – |
| 5 | – | – | 1.0043 | 0.2134 | – | 4014080 | – |
| 6 | – | – | 0.5792 | 0.2194 | – | 4710400 | – |
| 7 | – | – | 0.6498 | 0.1199 | – | 4636672 | – |
| 8 | – | – | 0.7294 | 0.1537 | – | 24948736 | – |
| 9 | – | – | 0.5849 | 0.1307 | – | 24051712 | – |
| 10 | – | – | 0.6994 | 0.1439 | – | 5292032 | – |
| 11 | – | – | 4.8938 | 0.3148 | – | – | – |
| 12 | – | – | 3.9618 | 0.2902 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
