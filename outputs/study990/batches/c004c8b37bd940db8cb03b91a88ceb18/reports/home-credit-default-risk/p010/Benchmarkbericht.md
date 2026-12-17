# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48810 | 0.91940 |
| 2 | home-credit-default-risk | logistic | 456 | central | identity / 1 | 0.49020 | 0.91934 |
| 3 | home-credit-default-risk | logistic | 123 | central | identity / 1 | 0.49099 | 0.91939 |
| 4 | home-credit-default-risk | logistic | 42 | central | identity / 1 | 0.49028 | 0.91908 |
| 5 | home-credit-default-risk | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48728 | 0.91930 |
| 6 | home-credit-default-risk | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.48684 | 0.91914 |
| 7 | home-credit-default-risk | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 8 | home-credit-default-risk | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |
| 9 | home-credit-default-risk | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 0.47897 | 0.91927 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 3 | paired | -0.00289 | +0.00002 |
| 5 | – | 2 | paired | -0.00291 | -0.00003 |
| 6 | – | 4 | paired | -0.00345 | +0.00007 |
| 7 | – | 4 | paired | -0.01131 | +0.00020 |
| 8 | – | 3 | paired | -0.01202 | -0.00011 |
| 9 | – | 2 | paired | -0.01123 | -0.00007 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.01152 | +0.00001 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 2 / raw_feature_group / CONCENTRATED | 3/3 | -0.00308 | +0.00002 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.3613 | 1.0699 | – | 35074048 | – |
| 2 | – | – | 13.0563 | 1.0333 | – | – | – |
| 3 | – | – | 23.0459 | 1.3851 | – | – | – |
| 4 | – | – | 28.7518 | 1.2633 | – | – | – |
| 5 | – | – | 5.2825 | 0.9187 | – | 33665024 | – |
| 6 | – | – | 11.6281 | 0.8071 | – | 26456064 | – |
| 7 | – | – | 2.5221 | 0.7852 | – | 7434240 | – |
| 8 | – | – | 1.9310 | 0.5785 | – | 5767168 | – |
| 9 | – | – | 1.7449 | 0.6973 | – | 6078464 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
