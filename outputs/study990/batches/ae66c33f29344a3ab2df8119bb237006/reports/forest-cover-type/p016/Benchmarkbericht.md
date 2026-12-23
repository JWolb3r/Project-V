# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 3 | forest-cover-type | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28060 | 0.56538 |
| 4 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.40391 | 0.70410 |
| 5 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36244 | 0.60070 |
| 6 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 7 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.37088 | 0.68994 |
| 8 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.41750 | 0.69724 |
| 9 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.35826 | 0.57724 |
| 10 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.28353 | 0.57270 |
| 11 | forest-cover-type | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31196 | 0.55164 |
| 12 | forest-cover-type | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.27296 | 0.55677 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | – | 2 | paired | -0.25461 | -0.15916 |
| 4 | – | 6 | paired | -0.12612 | -0.02227 |
| 5 | – | 2 | paired | -0.17277 | -0.12384 |
| 7 | – | 2 | paired | -0.16434 | -0.03460 |
| 8 | – | 1 | paired | -0.11913 | -0.02685 |
| 9 | – | 6 | paired | -0.17176 | -0.14913 |
| 10 | – | 1 | paired | -0.25310 | -0.15139 |
| 11 | – | 1 | paired | -0.22466 | -0.17245 |
| 12 | – | 6 | paired | -0.25706 | -0.16960 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.13934 | -0.05765 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.19640 | -0.11171 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.24544 | -0.16707 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 47.1105 | 0.8495 | – | – | – |
| 2 | – | – | 49.9309 | 1.0943 | – | – | – |
| 3 | – | – | 12.4313 | 0.9277 | – | 19353600 | – |
| 4 | – | – | 18.7986 | 0.8630 | – | 11833344 | – |
| 5 | – | – | 11.2854 | 0.6768 | – | 12873728 | – |
| 6 | – | – | 43.4517 | 0.8804 | – | – | – |
| 7 | – | – | 17.5658 | 0.7847 | – | 11776000 | – |
| 8 | – | – | 16.2637 | 0.8807 | – | 18894848 | – |
| 9 | – | – | 13.7340 | 0.9381 | – | 13295616 | – |
| 10 | – | – | 11.0545 | 1.1428 | – | 19337216 | – |
| 11 | – | – | 9.3568 | 0.8590 | – | 24772608 | – |
| 12 | – | – | 11.1863 | 0.8067 | – | 21250048 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
