# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.14336 | 0.52398 |
| 2 | unsw-nb15-multiclass | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27189 | 0.69048 |
| 3 | unsw-nb15-multiclass | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27457 | 0.68111 |
| 4 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19241 | 0.54204 |
| 5 | unsw-nb15-multiclass | logistic | 123 | central | identity / 1 | 0.34782 | 0.71735 |
| 6 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.17372 | 0.54586 |
| 7 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.15206 | 0.52377 |
| 8 | unsw-nb15-multiclass | logistic | 456 | central | identity / 1 | 0.34944 | 0.71765 |
| 9 | unsw-nb15-multiclass | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.27366 | 0.68750 |
| 10 | unsw-nb15-multiclass | logistic | 42 | central | identity / 1 | 0.34870 | 0.71994 |
| 11 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.17760 | 0.52651 |
| 12 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.13865 | 0.48779 |
| 13 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16515 | 0.53318 |
| 14 | unsw-nb15-multiclass | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.18583 | 0.54157 |
| 15 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16166 | 0.53628 |
| 16 | unsw-nb15-multiclass | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.16871 | 0.54198 |
| 17 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19138 | 0.53823 |
| 18 | unsw-nb15-multiclass | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.19917 | 0.56071 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.20446 | -0.19336 |
| 2 | – | 5 | paired | -0.07594 | -0.02686 |
| 3 | – | 8 | paired | -0.07487 | -0.03653 |
| 4 | – | 10 | paired | -0.15629 | -0.17790 |
| 6 | – | 8 | paired | -0.17573 | -0.17179 |
| 7 | – | 10 | paired | -0.19664 | -0.19617 |
| 9 | – | 10 | paired | -0.07504 | -0.03244 |
| 11 | – | 8 | paired | -0.17185 | -0.19114 |
| 12 | – | 8 | paired | -0.21080 | -0.22985 |
| 13 | – | 10 | paired | -0.18356 | -0.18676 |
| 14 | – | 8 | paired | -0.16361 | -0.17607 |
| 15 | – | 5 | paired | -0.18617 | -0.18106 |
| 16 | – | 10 | paired | -0.18000 | -0.17796 |
| 17 | – | 5 | paired | -0.15645 | -0.17911 |
| 18 | – | 5 | paired | -0.14866 | -0.15663 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.15878 | -0.17770 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.16813 | -0.16879 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.19961 | -0.20333 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.07528 | -0.03195 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.18488 | -0.18946 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.0833 | 0.5357 | – | 4128768 | – |
| 2 | – | – | 22.2910 | 1.9639 | – | 23494656 | – |
| 3 | – | – | 24.2638 | 2.5925 | – | 24633344 | – |
| 4 | – | – | 7.2813 | 0.6158 | – | 3760128 | – |
| 5 | – | – | 41.5771 | 2.0716 | – | – | – |
| 6 | – | – | 5.2498 | 1.1644 | – | 4653056 | – |
| 7 | – | – | 4.6318 | 0.5896 | – | 2285568 | – |
| 8 | – | – | 48.8763 | 1.9598 | – | – | – |
| 9 | – | – | 22.7955 | 1.9382 | – | 26386432 | – |
| 10 | – | – | 40.8879 | 2.3552 | – | – | – |
| 11 | – | – | 7.2199 | 0.7986 | – | 3670016 | – |
| 12 | – | – | 5.2027 | 1.1957 | – | 3313664 | – |
| 13 | – | – | 6.2329 | 0.5931 | – | 4063232 | – |
| 14 | – | – | 5.3606 | 0.7940 | – | 5558272 | – |
| 15 | – | – | 5.7892 | 0.5704 | – | 3796992 | – |
| 16 | – | – | 4.9448 | 0.5031 | – | 3563520 | – |
| 17 | – | – | 7.4615 | 0.6854 | – | 3735552 | – |
| 18 | – | – | 6.0891 | 0.7968 | – | 3993600 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
