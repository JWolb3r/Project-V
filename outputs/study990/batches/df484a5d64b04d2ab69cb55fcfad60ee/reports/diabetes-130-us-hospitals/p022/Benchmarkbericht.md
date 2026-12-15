# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 2 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.37351 | 0.57790 |
| 3 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23612 | 0.54326 |
| 4 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 5 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.35672 | 0.57417 |
| 6 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30692 | 0.54424 |
| 7 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.29659 | 0.55135 |
| 8 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32131 | 0.55111 |
| 9 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.34954 | 0.57154 |
| 10 | diabetes-130-us-hospitals | logistic | 123 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.32347 | 0.54899 |
| 11 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30537 | 0.54934 |
| 12 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.30085 | 0.54747 |
| 13 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.24093 | 0.53797 |
| 14 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 15 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.28727 | 0.54077 |
| 16 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27773 | 0.54313 |
| 17 | diabetes-130-us-hospitals | logistic | 42 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.23776 | 0.53758 |
| 18 | diabetes-130-us-hospitals | logistic | 456 | party_local | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 0.27311 | 0.54328 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 4 | paired | -0.02608 | -0.00749 |
| 3 | – | 1 | paired | -0.16360 | -0.04067 |
| 5 | – | 14 | paired | -0.04215 | -0.01143 |
| 6 | – | 4 | paired | -0.09267 | -0.04115 |
| 7 | – | 1 | paired | -0.10314 | -0.03257 |
| 8 | – | 1 | paired | -0.07841 | -0.03282 |
| 9 | – | 1 | paired | -0.05019 | -0.01239 |
| 10 | – | 1 | paired | -0.07626 | -0.03494 |
| 11 | – | 14 | paired | -0.09350 | -0.03626 |
| 12 | – | 4 | paired | -0.09873 | -0.03792 |
| 13 | – | 4 | paired | -0.15866 | -0.04742 |
| 15 | – | 14 | paired | -0.11160 | -0.04483 |
| 16 | – | 14 | paired | -0.12114 | -0.04247 |
| 17 | – | 4 | paired | -0.16183 | -0.04781 |
| 18 | – | 14 | paired | -0.12576 | -0.04232 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10947 | -0.03954 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07675 | -0.02754 |
| logistic | label_holder_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09002 | -0.03093 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10247 | -0.03952 |
| logistic | party_local | central | RANDOM / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.12253 | -0.03330 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 107.2236 | 0.6887 | – | – | – |
| 2 | – | – | 12.1569 | 0.2686 | – | 14032896 | – |
| 3 | – | – | 2.4707 | 0.1739 | – | 15056896 | – |
| 4 | – | – | 105.0189 | 0.6991 | – | – | – |
| 5 | – | – | 11.0492 | 0.3035 | – | 14143488 | – |
| 6 | – | – | 11.1697 | 0.3594 | – | 13635584 | – |
| 7 | – | – | 3.8252 | 0.1499 | – | 12005376 | – |
| 8 | – | – | 11.3635 | 0.3894 | – | 13520896 | – |
| 9 | – | – | 11.0314 | 0.3480 | – | 94752768 | – |
| 10 | – | – | 12.2519 | 0.3271 | – | 13316096 | – |
| 11 | – | – | 11.3081 | 0.2267 | – | 13729792 | – |
| 12 | – | – | 7.3493 | 0.3357 | – | 101396480 | – |
| 13 | – | – | 5.9623 | 0.2375 | – | 11878400 | – |
| 14 | – | – | 117.4893 | 0.6603 | – | – | – |
| 15 | – | – | 6.8062 | 0.2289 | – | 14626816 | – |
| 16 | – | – | 5.8636 | 0.2363 | – | 98308096 | – |
| 17 | – | – | 1.2370 | 0.1657 | – | 12115968 | – |
| 18 | – | – | 3.1477 | 0.2037 | – | 15138816 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
