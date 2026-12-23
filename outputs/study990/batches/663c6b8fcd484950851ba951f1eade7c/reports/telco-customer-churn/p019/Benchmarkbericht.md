# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | telco-customer-churn | logistic | 42 | central | identity / 1 | 0.73354 | 0.80625 |
| 2 | telco-customer-churn | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.74650 | 0.81050 |
| 3 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.67897 | 0.77786 |
| 4 | telco-customer-churn | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.71953 | 0.79773 |
| 5 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.66409 | 0.76650 |
| 6 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.68307 | 0.78070 |
| 7 | telco-customer-churn | logistic | 456 | central | identity / 1 | 0.74958 | 0.81263 |
| 8 | telco-customer-churn | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.63718 | 0.75444 |
| 9 | telco-customer-churn | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57262 | 0.75089 |
| 10 | telco-customer-churn | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.72753 | 0.80412 |
| 11 | telco-customer-churn | logistic | 123 | central | identity / 1 | 0.75024 | 0.81618 |
| 12 | telco-customer-churn | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.57286 | 0.74947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 7 | paired | -0.00309 | -0.00213 |
| 3 | – | 11 | paired | -0.07127 | -0.03833 |
| 4 | – | 1 | paired | -0.01401 | -0.00852 |
| 5 | – | 7 | paired | -0.08550 | -0.04613 |
| 6 | – | 1 | paired | -0.05047 | -0.02555 |
| 8 | – | 7 | paired | -0.11240 | -0.05820 |
| 9 | – | 11 | paired | -0.17762 | -0.06529 |
| 10 | – | 11 | paired | -0.02270 | -0.01207 |
| 12 | – | 1 | paired | -0.16068 | -0.05678 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.01327 | -0.00757 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.15023 | -0.06009 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.06908 | -0.03667 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1940 | 0.0430 | – | – | – |
| 2 | – | – | 0.0373 | 0.0190 | – | 5771264 | – |
| 3 | – | – | 0.0380 | 0.0216 | – | 221184 | – |
| 4 | – | – | 0.0598 | 0.0182 | – | 6737920 | – |
| 5 | – | – | 0.0619 | 0.0205 | – | 24576 | – |
| 6 | – | – | 0.0450 | 0.0214 | – | 126976 | – |
| 7 | – | – | 0.1912 | 0.0548 | – | – | – |
| 8 | – | – | 0.0478 | 0.0199 | – | 16384 | – |
| 9 | – | – | 0.0350 | 0.0201 | – | 20480 | – |
| 10 | – | – | 0.0358 | 0.0207 | – | 6217728 | – |
| 11 | – | – | 0.1560 | 0.0656 | – | – | – |
| 12 | – | – | 0.0801 | 0.0998 | – | 221184 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
