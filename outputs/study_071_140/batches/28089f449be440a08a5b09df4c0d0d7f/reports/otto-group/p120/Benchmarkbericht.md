# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.40968 | 0.61312 |
| 3 | otto-group | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50979 | 0.68883 |
| 3 | otto-group | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.40968 | 0.61312 |
| 3 | otto-group | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50979 | 0.68883 |
| 3 | otto-group | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50979 | 0.68883 |
| 3 | otto-group | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.52822 | 0.70394 |
| 3 | otto-group | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.45089 | 0.66435 |
| 3 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50979 | 0.68883 |
| 3 | otto-group | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50979 | 0.68883 |
| 3 | otto-group | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.44219 | 0.64092 |
| 3 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.66426 | 0.75121 |
| 3 | otto-group | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.40968 | 0.61312 |
| 3 | otto-group | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50979 | 0.68883 |
| 4 | otto-group | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50192 | 0.67599 |
| 4 | otto-group | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39710 | 0.61450 |
| 4 | otto-group | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50192 | 0.67599 |
| 4 | otto-group | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50192 | 0.67599 |
| 4 | otto-group | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53030 | 0.70071 |
| 4 | otto-group | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.46370 | 0.66694 |
| 4 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50192 | 0.67599 |
| 4 | otto-group | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50192 | 0.67599 |
| 4 | otto-group | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.41665 | 0.63243 |
| 4 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.65523 | 0.74620 |
| 4 | otto-group | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39710 | 0.61450 |
| 4 | otto-group | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.50192 | 0.67599 |
| 5 | otto-group | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.39710 | 0.61450 |
| 6 | otto-group | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47981 | 0.67696 |
| 6 | otto-group | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42948 | 0.62387 |
| 6 | otto-group | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48082 | 0.64884 |
| 6 | otto-group | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47916 | 0.66548 |
| 6 | otto-group | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.53014 | 0.70596 |
| 6 | otto-group | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.44727 | 0.66193 |
| 6 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47916 | 0.66548 |
| 6 | otto-group | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.47916 | 0.66548 |
| 6 | otto-group | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.43572 | 0.63332 |
| 6 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.64461 | 0.74426 |
| 6 | otto-group | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42948 | 0.62387 |
| 6 | otto-group | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.48244 | 0.66015 |
| 7 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 8 | otto-group | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 0.42948 | 0.62387 |
| 9 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.25460 | -0.13906 |
| 3 | backward_elimination | 1 | paired | -0.15449 | -0.06335 |
| 3 | best_party | 1 | paired | -0.25460 | -0.13906 |
| 3 | cost_aware | 1 | paired | -0.15449 | -0.06335 |
| 3 | diversity_selection | 1 | paired | -0.15449 | -0.06335 |
| 3 | dynamic_selection | 1 | paired | -0.13606 | -0.04824 |
| 3 | equal_weights | 1 | paired | -0.21339 | -0.08783 |
| 3 | exhaustive_selection | 1 | paired | -0.15449 | -0.06335 |
| 3 | forward_selection | 1 | paired | -0.15449 | -0.06335 |
| 3 | learned_weights | 1 | paired | -0.22209 | -0.11126 |
| 3 | stacking | 1 | paired | -0.00003 | -0.00097 |
| 3 | threshold | 1 | paired | -0.25460 | -0.13906 |
| 3 | top_k | 1 | paired | -0.15449 | -0.06335 |
| 4 | backward_elimination | 7 | paired | -0.16893 | -0.08153 |
| 4 | best_party | 7 | paired | -0.27375 | -0.14302 |
| 4 | cost_aware | 7 | paired | -0.16893 | -0.08153 |
| 4 | diversity_selection | 7 | paired | -0.16893 | -0.08153 |
| 4 | dynamic_selection | 7 | paired | -0.14055 | -0.05680 |
| 4 | equal_weights | 7 | paired | -0.20715 | -0.09058 |
| 4 | exhaustive_selection | 7 | paired | -0.16893 | -0.08153 |
| 4 | forward_selection | 7 | paired | -0.16893 | -0.08153 |
| 4 | learned_weights | 7 | paired | -0.25420 | -0.12508 |
| 4 | stacking | 7 | paired | -0.01563 | -0.01131 |
| 4 | threshold | 7 | paired | -0.27375 | -0.14302 |
| 4 | top_k | 7 | paired | -0.16893 | -0.08153 |
| 5 | – | 7 | paired | -0.27375 | -0.14302 |
| 6 | backward_elimination | 9 | paired | -0.18250 | -0.07773 |
| 6 | best_party | 9 | paired | -0.23284 | -0.13082 |
| 6 | cost_aware | 9 | paired | -0.18149 | -0.10585 |
| 6 | diversity_selection | 9 | paired | -0.18316 | -0.08920 |
| 6 | dynamic_selection | 9 | paired | -0.13218 | -0.04872 |
| 6 | equal_weights | 9 | paired | -0.21505 | -0.09276 |
| 6 | exhaustive_selection | 9 | paired | -0.18316 | -0.08920 |
| 6 | forward_selection | 9 | paired | -0.18316 | -0.08920 |
| 6 | learned_weights | 9 | paired | -0.22659 | -0.12136 |
| 6 | stacking | 9 | paired | -0.01771 | -0.01042 |
| 6 | threshold | 9 | paired | -0.23284 | -0.13082 |
| 6 | top_k | 9 | paired | -0.17988 | -0.09454 |
| 8 | – | 9 | paired | -0.23284 | -0.13082 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.16830 | -0.08358 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.23430 | -0.11924 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.25373 | -0.13763 |
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.16864 | -0.07420 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.16886 | -0.07803 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.25373 | -0.13763 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.13626 | -0.05126 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.01112 | -0.00757 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.25373 | -0.13763 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.21186 | -0.09039 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.16886 | -0.07803 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.16777 | -0.07980 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / raw_feature_group / CONCENTRATED | 3/3 | -0.16886 | -0.07803 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.7690 | 0.0396 | – | – | – |
| 2 | – | – | 0.0052 | 0.0273 | – | – | – |
| 3 | – | – | 6.5188 | – | backward_elimination 0.0390, best_party 0.0131, cost_aware 0.0380, diversity_selection 0.0369, dynamic_selection 0.0661, equal_weights 0.0624, exhaustive_selection 0.0372, forward_selection 0.0375, learned_weights 0.0642, stacking 0.0768, threshold 0.0136, top_k 0.0373 | – | – |
| 4 | – | – | 6.0438 | – | backward_elimination 0.0382, best_party 0.0137, cost_aware 0.0380, diversity_selection 0.0376, dynamic_selection 0.0636, equal_weights 0.0617, exhaustive_selection 0.0441, forward_selection 0.0401, learned_weights 0.0616, stacking 0.0609, threshold 0.0130, top_k 0.0362 | – | – |
| 5 | – | – | 0.0040 | 0.0216 | – | – | – |
| 6 | – | – | 6.3930 | – | backward_elimination 0.0379, best_party 0.0132, cost_aware 0.0251, diversity_selection 0.0371, dynamic_selection 0.0635, equal_weights 0.0595, exhaustive_selection 0.0368, forward_selection 0.0361, learned_weights 0.0608, stacking 0.0609, threshold 0.0130, top_k 0.0374 | – | – |
| 7 | – | – | 12.7822 | 0.0382 | – | – | – |
| 8 | – | – | 0.0051 | 0.0251 | – | – | – |
| 9 | – | – | 12.2209 | 0.0391 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
