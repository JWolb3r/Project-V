# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60765 | 0.60798 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60764 | 0.60797 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60764 | 0.60797 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60753 | 0.60786 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69210 | 0.69509 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.50295 | 0.51017 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60765 | 0.60798 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60765 | 0.60798 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55362 | 0.55427 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.69684 | 0.70047 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60764 | 0.60797 |
| 1 | unsw-nb15-binary | naive_bayes | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60764 | 0.60797 |
| 2 | unsw-nb15-binary | naive_bayes | 456 | central | identity / 1 | 0.62206 | 0.62214 |
| 3 | unsw-nb15-binary | naive_bayes | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60765 | 0.60798 |
| 4 | unsw-nb15-binary | naive_bayes | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60764 | 0.60797 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62730 | 0.62730 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60764 | 0.60797 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60764 | 0.60797 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62730 | 0.62730 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.55223 | 0.64783 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62730 | 0.62730 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62730 | 0.62730 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60764 | 0.60797 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60764 | 0.60797 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62998 | 0.62999 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60764 | 0.60797 |
| 5 | unsw-nb15-binary | naive_bayes | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.62730 | 0.62730 |
| 6 | unsw-nb15-binary | naive_bayes | 123 | central | identity / 1 | 0.62171 | 0.62180 |
| 7 | unsw-nb15-binary | naive_bayes | 42 | central | identity / 1 | 0.62173 | 0.62182 |
| 8 | unsw-nb15-binary | naive_bayes | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63460 | 0.63461 |
| 8 | unsw-nb15-binary | naive_bayes | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60765 | 0.60798 |
| 8 | unsw-nb15-binary | naive_bayes | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60765 | 0.60798 |
| 8 | unsw-nb15-binary | naive_bayes | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63460 | 0.63461 |
| 8 | unsw-nb15-binary | naive_bayes | 456 | party_local / dynamic_selection (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.64674 | 0.67224 |
| 8 | unsw-nb15-binary | naive_bayes | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63460 | 0.63461 |
| 8 | unsw-nb15-binary | naive_bayes | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63460 | 0.63461 |
| 8 | unsw-nb15-binary | naive_bayes | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60765 | 0.60798 |
| 8 | unsw-nb15-binary | naive_bayes | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.61413 | 0.64647 |
| 8 | unsw-nb15-binary | naive_bayes | 456 | party_local / stacking | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63638 | 0.63640 |
| 8 | unsw-nb15-binary | naive_bayes | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60765 | 0.60798 |
| 8 | unsw-nb15-binary | naive_bayes | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.63460 | 0.63461 |
| 9 | unsw-nb15-binary | naive_bayes | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 0.60764 | 0.60797 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 6 | paired | -0.01407 | -0.01382 |
| 1 | best_party | 6 | paired | -0.01407 | -0.01383 |
| 1 | cost_aware | 6 | paired | -0.01407 | -0.01383 |
| 1 | diversity_selection | 6 | paired | -0.01418 | -0.01394 |
| 1 | dynamic_selection | 6 | paired | +0.07039 | +0.07329 |
| 1 | equal_weights | 6 | paired | -0.11876 | -0.11163 |
| 1 | exhaustive_selection | 6 | paired | -0.01407 | -0.01382 |
| 1 | forward_selection | 6 | paired | -0.01407 | -0.01382 |
| 1 | learned_weights | 6 | paired | -0.06809 | -0.06753 |
| 1 | stacking | 6 | paired | +0.07513 | +0.07867 |
| 1 | threshold | 6 | paired | -0.01407 | -0.01383 |
| 1 | top_k | 6 | paired | -0.01407 | -0.01383 |
| 3 | – | 2 | paired | -0.01441 | -0.01417 |
| 4 | – | 6 | paired | -0.01407 | -0.01383 |
| 5 | backward_elimination | 7 | paired | +0.00557 | +0.00549 |
| 5 | best_party | 7 | paired | -0.01409 | -0.01385 |
| 5 | cost_aware | 7 | paired | -0.01409 | -0.01385 |
| 5 | diversity_selection | 7 | paired | +0.00557 | +0.00549 |
| 5 | dynamic_selection | 7 | paired | -0.06950 | +0.02601 |
| 5 | equal_weights | 7 | paired | +0.00557 | +0.00549 |
| 5 | exhaustive_selection | 7 | paired | +0.00557 | +0.00549 |
| 5 | forward_selection | 7 | paired | -0.01409 | -0.01385 |
| 5 | learned_weights | 7 | paired | -0.01409 | -0.01385 |
| 5 | stacking | 7 | paired | +0.00825 | +0.00817 |
| 5 | threshold | 7 | paired | -0.01409 | -0.01385 |
| 5 | top_k | 7 | paired | +0.00557 | +0.00549 |
| 8 | backward_elimination | 2 | paired | +0.01254 | +0.01247 |
| 8 | best_party | 2 | paired | -0.01441 | -0.01417 |
| 8 | cost_aware | 2 | paired | -0.01441 | -0.01417 |
| 8 | diversity_selection | 2 | paired | +0.01254 | +0.01247 |
| 8 | dynamic_selection | 2 | paired | +0.02468 | +0.05010 |
| 8 | equal_weights | 2 | paired | +0.01254 | +0.01247 |
| 8 | exhaustive_selection | 2 | paired | +0.01254 | +0.01247 |
| 8 | forward_selection | 2 | paired | -0.01441 | -0.01417 |
| 8 | learned_weights | 2 | paired | -0.00793 | +0.02432 |
| 8 | stacking | 2 | paired | +0.01432 | +0.01426 |
| 8 | threshold | 2 | paired | -0.01441 | -0.01417 |
| 8 | top_k | 2 | paired | +0.01254 | +0.01247 |
| 9 | – | 7 | paired | -0.01409 | -0.01385 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| naive_bayes | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.03257 | +0.03370 |
| naive_bayes | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01419 | -0.01395 |
| naive_bayes | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01419 | -0.01395 |
| naive_bayes | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00131 | +0.00134 |
| naive_bayes | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01419 | -0.01395 |
| naive_bayes | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03004 | -0.01902 |
| naive_bayes | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00852 | +0.04980 |
| naive_bayes | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00135 | +0.00138 |
| naive_bayes | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00135 | +0.00137 |
| naive_bayes | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01419 | -0.01395 |
| naive_bayes | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | +0.00135 | +0.00138 |
| naive_bayes | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.03355 | -0.03123 |
| naive_bayes | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / raw_feature_group / CONCENTRATED | 3/3 | -0.01419 | -0.01395 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9747 | – | backward_elimination 3.0046, best_party 2.1795, cost_aware 1.9224, diversity_selection 3.0395, dynamic_selection 3.1198, equal_weights 2.8582, exhaustive_selection 2.8926, forward_selection 2.8118, learned_weights 3.1334, stacking 3.4530, threshold 2.3407, top_k 3.0475 | 25694208 | – |
| 2 | – | – | 0.8275 | 2.6868 | – | – | – |
| 3 | – | – | 0.0582 | 2.0797 | – | 4956160 | – |
| 4 | – | – | 0.0769 | 2.2458 | – | 4571136 | – |
| 5 | – | – | 0.8851 | – | backward_elimination 3.3465, best_party 1.8515, cost_aware 2.6709, diversity_selection 3.2635, dynamic_selection 4.0400, equal_weights 3.3521, exhaustive_selection 5.3018, forward_selection 2.6218, learned_weights 3.5213, stacking 4.0024, threshold 2.5732, top_k 3.5851 | 26345472 | – |
| 6 | – | – | 1.2278 | 3.0611 | – | – | – |
| 7 | – | – | 0.8760 | 2.3719 | – | – | – |
| 8 | – | – | 0.8862 | – | backward_elimination 3.4022, best_party 2.6145, cost_aware 2.8828, diversity_selection 3.4758, dynamic_selection 3.2183, equal_weights 2.7176, exhaustive_selection 3.1243, forward_selection 2.5012, learned_weights 3.1534, stacking 3.2334, threshold 1.9064, top_k 3.5177 | 24084480 | – |
| 9 | – | – | 0.0345 | 2.2216 | – | 3207168 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
