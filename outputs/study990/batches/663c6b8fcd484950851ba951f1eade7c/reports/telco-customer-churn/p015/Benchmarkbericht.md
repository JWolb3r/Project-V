# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73235 | 0.80341 |
| 3 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.72434 | 0.79915 |
| 4 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 5 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70673 | 0.79205 |
| 6 | telco-customer-churn | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71251 | 0.79418 |
| 7 | telco-customer-churn | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71883 | 0.80128 |
| 8 | telco-customer-churn | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.73481 | 0.80483 |
| 9 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 10 | telco-customer-churn | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71142 | 0.79560 |
| 11 | telco-customer-churn | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.70462 | 0.78282 |
| 12 | telco-customer-churn | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.67785 | 0.77431 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.01724 | -0.00923 |
| 3 | – | 9 | paired | -0.02589 | -0.01703 |
| 5 | – | 1 | paired | -0.02681 | -0.01419 |
| 6 | – | 9 | paired | -0.03773 | -0.02200 |
| 7 | – | 9 | paired | -0.03141 | -0.01490 |
| 8 | – | 4 | paired | -0.01478 | -0.00781 |
| 10 | – | 1 | paired | -0.02212 | -0.01065 |
| 11 | – | 1 | paired | -0.02892 | -0.02342 |
| 12 | – | 4 | paired | -0.07174 | -0.03833 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02504 | -0.01538 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04386 | -0.02366 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02332 | -0.01348 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1828 | 0.0526 | – | – | – |
| 2 | – | – | 0.0458 | 0.0336 | – | 45056 | – |
| 3 | – | – | 0.0757 | 0.0351 | – | 167936 | – |
| 4 | – | – | 0.3237 | 0.0644 | – | – | – |
| 5 | – | – | 0.0616 | 0.0745 | – | 274432 | – |
| 6 | – | – | 0.0653 | 0.0240 | – | 4575232 | – |
| 7 | – | – | 0.0564 | 0.0219 | – | 20480 | – |
| 8 | – | – | 0.0530 | 0.0593 | – | 4096 | – |
| 9 | – | – | 0.1371 | 0.0454 | – | – | – |
| 10 | – | – | 0.0548 | 0.0256 | – | 6664192 | – |
| 11 | – | – | 0.0541 | 0.0353 | – | 159744 | – |
| 12 | – | – | 0.0514 | 0.0355 | – | 5644288 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
