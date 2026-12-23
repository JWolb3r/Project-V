# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | naive_bayes | 42 | central | identity / 1 | 0.24420 | 0.24290 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33641 | 0.37091 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31581 | 0.37184 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33641 | 0.37091 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33641 | 0.37091 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.36447 | 0.42856 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.22166 | 0.22084 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33641 | 0.37091 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33641 | 0.37091 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31281 | 0.36724 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.23361 | 0.53944 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.31581 | 0.37184 |
| 2 | diabetes-130-us-hospitals | naive_bayes | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33641 | 0.37091 |
| 3 | diabetes-130-us-hospitals | naive_bayes | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.24555 | 0.24462 |
| 4 | diabetes-130-us-hospitals | naive_bayes | 123 | central | identity / 1 | 0.21265 | 0.21810 |
| 5 | diabetes-130-us-hospitals | naive_bayes | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26824 | 0.27585 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29136 | 0.30800 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29136 | 0.30800 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29136 | 0.30800 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29136 | 0.30800 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.33437 | 0.35066 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.13656 | 0.15178 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29136 | 0.30800 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29136 | 0.30800 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.27960 | 0.28494 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.23521 | 0.54224 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29136 | 0.30800 |
| 6 | diabetes-130-us-hospitals | naive_bayes | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.29136 | 0.30800 |
| 7 | diabetes-130-us-hospitals | naive_bayes | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.16141 | 0.17651 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26824 | 0.27585 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26824 | 0.27585 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26824 | 0.27585 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26824 | 0.27585 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.32192 | 0.33118 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.13906 | 0.15572 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26824 | 0.27585 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26824 | 0.27585 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.24062 | 0.23735 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.23468 | 0.54326 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26824 | 0.27585 |
| 8 | diabetes-130-us-hospitals | naive_bayes | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 0.26824 | 0.27585 |
| 9 | diabetes-130-us-hospitals | naive_bayes | 456 | central | identity / 1 | 0.20416 | 0.20794 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | +0.09221 | +0.12801 |
| 2 | best_party | 1 | paired | +0.07162 | +0.12894 |
| 2 | cost_aware | 1 | paired | +0.09221 | +0.12801 |
| 2 | diversity_selection | 1 | paired | +0.09221 | +0.12801 |
| 2 | dynamic_selection | 1 | paired | +0.12027 | +0.18565 |
| 2 | equal_weights | 1 | paired | -0.02253 | -0.02207 |
| 2 | exhaustive_selection | 1 | paired | +0.09221 | +0.12801 |
| 2 | forward_selection | 1 | paired | +0.09221 | +0.12801 |
| 2 | learned_weights | 1 | paired | +0.06861 | +0.12434 |
| 2 | stacking | 1 | paired | -0.01059 | +0.29654 |
| 2 | threshold | 1 | paired | +0.07162 | +0.12894 |
| 2 | top_k | 1 | paired | +0.09221 | +0.12801 |
| 3 | – | 1 | paired | +0.00135 | +0.00171 |
| 5 | – | 4 | paired | +0.05559 | +0.05775 |
| 6 | backward_elimination | 9 | paired | +0.08720 | +0.10005 |
| 6 | best_party | 9 | paired | +0.08720 | +0.10005 |
| 6 | cost_aware | 9 | paired | +0.08720 | +0.10005 |
| 6 | diversity_selection | 9 | paired | +0.08720 | +0.10005 |
| 6 | dynamic_selection | 9 | paired | +0.13021 | +0.14272 |
| 6 | equal_weights | 9 | paired | -0.06760 | -0.05616 |
| 6 | exhaustive_selection | 9 | paired | +0.08720 | +0.10005 |
| 6 | forward_selection | 9 | paired | +0.08720 | +0.10005 |
| 6 | learned_weights | 9 | paired | +0.07544 | +0.07700 |
| 6 | stacking | 9 | paired | +0.03105 | +0.33430 |
| 6 | threshold | 9 | paired | +0.08720 | +0.10005 |
| 6 | top_k | 9 | paired | +0.08720 | +0.10005 |
| 7 | – | 9 | paired | -0.04275 | -0.03143 |
| 8 | backward_elimination | 4 | paired | +0.05559 | +0.05775 |
| 8 | best_party | 4 | paired | +0.05559 | +0.05775 |
| 8 | cost_aware | 4 | paired | +0.05559 | +0.05775 |
| 8 | diversity_selection | 4 | paired | +0.05559 | +0.05775 |
| 8 | dynamic_selection | 4 | paired | +0.10928 | +0.11307 |
| 8 | equal_weights | 4 | paired | -0.07359 | -0.06239 |
| 8 | exhaustive_selection | 4 | paired | +0.05559 | +0.05775 |
| 8 | forward_selection | 4 | paired | +0.05559 | +0.05775 |
| 8 | learned_weights | 4 | paired | +0.02798 | +0.01925 |
| 8 | stacking | 4 | paired | +0.02203 | +0.32516 |
| 8 | threshold | 4 | paired | +0.05559 | +0.05775 |
| 8 | top_k | 4 | paired | +0.05559 | +0.05775 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.01416 | +0.31866 |
| naive_bayes | party_local / threshold | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07147 | +0.09558 |
| naive_bayes | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07833 | +0.09527 |
| naive_bayes | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07833 | +0.09527 |
| naive_bayes | party_local / best_party | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07147 | +0.09558 |
| naive_bayes | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07833 | +0.09527 |
| naive_bayes | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07833 | +0.09527 |
| naive_bayes | label_holder_local | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.00473 | +0.00934 |
| naive_bayes | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.11992 | +0.14715 |
| naive_bayes | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | -0.05457 | -0.04687 |
| naive_bayes | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07833 | +0.09527 |
| naive_bayes | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.05734 | +0.07353 |
| naive_bayes | party_local / top_k | central | CORRELATION_DISPERSION / 3 / raw_feature_group / UNCONTROLLED | 3/3 | +0.07833 | +0.09527 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 4.0157 | 1.7632 | – | – | – |
| 2 | – | – | 2.3191 | – | backward_elimination 0.7085, best_party 0.3682, cost_aware 0.7812, diversity_selection 0.8536, dynamic_selection 1.2530, equal_weights 1.2060, exhaustive_selection 0.7450, forward_selection 0.6689, learned_weights 1.1228, stacking 1.2173, threshold 0.4123, top_k 0.7998 | 97509376 | – |
| 3 | – | – | 0.0319 | 0.5259 | – | 13590528 | – |
| 4 | – | – | 5.0221 | 1.3116 | – | – | – |
| 5 | – | – | 0.0347 | 0.4506 | – | 14233600 | – |
| 6 | – | – | 1.4576 | – | backward_elimination 0.4512, best_party 0.4259, cost_aware 0.4339, diversity_selection 0.3999, dynamic_selection 1.2599, equal_weights 1.3027, exhaustive_selection 0.4438, forward_selection 0.4416, learned_weights 1.2822, stacking 1.1980, threshold 0.3913, top_k 0.3683 | 95076352 | – |
| 7 | – | – | 0.0444 | 0.5083 | – | 14299136 | – |
| 8 | – | – | 1.5294 | – | backward_elimination 0.3624, best_party 0.3397, cost_aware 0.3370, diversity_selection 0.4213, dynamic_selection 1.3153, equal_weights 1.3340, exhaustive_selection 0.4317, forward_selection 0.4707, learned_weights 1.1263, stacking 1.1011, threshold 0.3773, top_k 0.4107 | 95969280 | – |
| 9 | – | – | 4.0976 | 1.2493 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
