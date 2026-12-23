# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42948 | 0.62387 |
| 2 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 3 | otto-group | linear_svm | 123 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47981 | 0.67696 |
| 3 | otto-group | linear_svm | 123 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42948 | 0.62387 |
| 3 | otto-group | linear_svm | 123 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48082 | 0.64884 |
| 3 | otto-group | linear_svm | 123 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47916 | 0.66548 |
| 3 | otto-group | linear_svm | 123 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53014 | 0.70596 |
| 3 | otto-group | linear_svm | 123 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.44727 | 0.66193 |
| 3 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47916 | 0.66548 |
| 3 | otto-group | linear_svm | 123 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.47916 | 0.66548 |
| 3 | otto-group | linear_svm | 123 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.43572 | 0.63332 |
| 3 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.64461 | 0.74426 |
| 3 | otto-group | linear_svm | 123 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.42948 | 0.62387 |
| 3 | otto-group | linear_svm | 123 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.48244 | 0.66015 |
| 4 | otto-group | linear_svm | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.40968 | 0.61312 |
| 5 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 6 | otto-group | linear_svm | 42 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50979 | 0.68883 |
| 6 | otto-group | linear_svm | 42 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.40968 | 0.61312 |
| 6 | otto-group | linear_svm | 42 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50979 | 0.68883 |
| 6 | otto-group | linear_svm | 42 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50979 | 0.68883 |
| 6 | otto-group | linear_svm | 42 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.52822 | 0.70394 |
| 6 | otto-group | linear_svm | 42 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.45089 | 0.66435 |
| 6 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50979 | 0.68883 |
| 6 | otto-group | linear_svm | 42 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50979 | 0.68883 |
| 6 | otto-group | linear_svm | 42 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.44219 | 0.64092 |
| 6 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.66426 | 0.75121 |
| 6 | otto-group | linear_svm | 42 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.40968 | 0.61312 |
| 6 | otto-group | linear_svm | 42 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50979 | 0.68883 |
| 7 | otto-group | linear_svm | 456 | party_local / backward_elimination | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50192 | 0.67599 |
| 7 | otto-group | linear_svm | 456 | party_local / best_party | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39710 | 0.61450 |
| 7 | otto-group | linear_svm | 456 | party_local / cost_aware | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50192 | 0.67599 |
| 7 | otto-group | linear_svm | 456 | party_local / diversity_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50192 | 0.67599 |
| 7 | otto-group | linear_svm | 456 | party_local / dynamic_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.53030 | 0.70071 |
| 7 | otto-group | linear_svm | 456 | party_local / equal_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.46370 | 0.66694 |
| 7 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50192 | 0.67599 |
| 7 | otto-group | linear_svm | 456 | party_local / forward_selection | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50192 | 0.67599 |
| 7 | otto-group | linear_svm | 456 | party_local / learned_weights | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.41665 | 0.63243 |
| 7 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.65523 | 0.74620 |
| 7 | otto-group | linear_svm | 456 | party_local / threshold | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39710 | 0.61450 |
| 7 | otto-group | linear_svm | 456 | party_local / top_k | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.50192 | 0.67599 |
| 8 | otto-group | linear_svm | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.39710 | 0.61450 |
| 9 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 9 | paired | -0.23284 | -0.13082 |
| 3 | backward_elimination | 9 | paired | -0.18250 | -0.07773 |
| 3 | best_party | 9 | paired | -0.23284 | -0.13082 |
| 3 | cost_aware | 9 | paired | -0.18149 | -0.10585 |
| 3 | diversity_selection | 9 | paired | -0.18316 | -0.08920 |
| 3 | dynamic_selection | 9 | paired | -0.13218 | -0.04872 |
| 3 | equal_weights | 9 | paired | -0.21505 | -0.09276 |
| 3 | exhaustive_selection | 9 | paired | -0.18316 | -0.08920 |
| 3 | forward_selection | 9 | paired | -0.18316 | -0.08920 |
| 3 | learned_weights | 9 | paired | -0.22659 | -0.12136 |
| 3 | stacking | 9 | paired | -0.01771 | -0.01042 |
| 3 | threshold | 9 | paired | -0.23284 | -0.13082 |
| 3 | top_k | 9 | paired | -0.17988 | -0.09454 |
| 4 | – | 2 | paired | -0.25460 | -0.13906 |
| 6 | backward_elimination | 2 | paired | -0.15449 | -0.06335 |
| 6 | best_party | 2 | paired | -0.25460 | -0.13906 |
| 6 | cost_aware | 2 | paired | -0.15449 | -0.06335 |
| 6 | diversity_selection | 2 | paired | -0.15449 | -0.06335 |
| 6 | dynamic_selection | 2 | paired | -0.13606 | -0.04824 |
| 6 | equal_weights | 2 | paired | -0.21339 | -0.08783 |
| 6 | exhaustive_selection | 2 | paired | -0.15449 | -0.06335 |
| 6 | forward_selection | 2 | paired | -0.15449 | -0.06335 |
| 6 | learned_weights | 2 | paired | -0.22209 | -0.11126 |
| 6 | stacking | 2 | paired | -0.00003 | -0.00097 |
| 6 | threshold | 2 | paired | -0.25460 | -0.13906 |
| 6 | top_k | 2 | paired | -0.15449 | -0.06335 |
| 7 | backward_elimination | 5 | paired | -0.16893 | -0.08153 |
| 7 | best_party | 5 | paired | -0.27375 | -0.14302 |
| 7 | cost_aware | 5 | paired | -0.16893 | -0.08153 |
| 7 | diversity_selection | 5 | paired | -0.16893 | -0.08153 |
| 7 | dynamic_selection | 5 | paired | -0.14055 | -0.05680 |
| 7 | equal_weights | 5 | paired | -0.20715 | -0.09058 |
| 7 | exhaustive_selection | 5 | paired | -0.16893 | -0.08153 |
| 7 | forward_selection | 5 | paired | -0.16893 | -0.08153 |
| 7 | learned_weights | 5 | paired | -0.25420 | -0.12508 |
| 7 | stacking | 5 | paired | -0.01563 | -0.01131 |
| 7 | threshold | 5 | paired | -0.27375 | -0.14302 |
| 7 | top_k | 5 | paired | -0.16893 | -0.08153 |
| 8 | – | 5 | paired | -0.27375 | -0.14302 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / backward_elimination | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.16864 | -0.07420 |
| linear_svm | party_local / diversity_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.16886 | -0.07803 |
| linear_svm | party_local / best_party | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.25373 | -0.13763 |
| linear_svm | party_local / threshold | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.25373 | -0.13763 |
| linear_svm | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.25373 | -0.13763 |
| linear_svm | party_local / top_k | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.16777 | -0.07980 |
| linear_svm | party_local / cost_aware | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.16830 | -0.08358 |
| linear_svm | party_local / learned_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.23430 | -0.11924 |
| linear_svm | party_local / stacking | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01112 | -0.00757 |
| linear_svm | party_local / forward_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.16886 | -0.07803 |
| linear_svm | party_local / equal_weights | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.21186 | -0.09039 |
| linear_svm | party_local / dynamic_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.13626 | -0.05126 |
| linear_svm | party_local / exhaustive_selection | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.16886 | -0.07803 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0044 | 0.0233 | – | – | – |
| 2 | – | – | 14.3261 | 0.0420 | – | – | – |
| 3 | – | – | 6.4280 | – | backward_elimination 0.0389, best_party 0.0137, cost_aware 0.0256, diversity_selection 0.0371, dynamic_selection 0.0635, equal_weights 0.0618, exhaustive_selection 0.0374, forward_selection 0.0367, learned_weights 0.0610, stacking 0.0769, threshold 0.0144, top_k 0.0370 | – | – |
| 4 | – | – | 0.0049 | 0.0243 | – | – | – |
| 5 | – | – | 12.9696 | 0.0412 | – | – | – |
| 6 | – | – | 6.5811 | – | backward_elimination 0.0399, best_party 0.0138, cost_aware 0.0377, diversity_selection 0.0376, dynamic_selection 0.0649, equal_weights 0.0630, exhaustive_selection 0.0375, forward_selection 0.0372, learned_weights 0.0617, stacking 0.0618, threshold 0.0128, top_k 0.0493 | – | – |
| 7 | – | – | 6.0283 | – | backward_elimination 0.0379, best_party 0.0129, cost_aware 0.0370, diversity_selection 0.0369, dynamic_selection 0.0644, equal_weights 0.0625, exhaustive_selection 0.0366, forward_selection 0.0371, learned_weights 0.0612, stacking 0.0630, threshold 0.0133, top_k 0.0372 | – | – |
| 8 | – | – | 0.0045 | 0.0233 | – | – | – |
| 9 | – | – | 12.2569 | 0.0418 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
