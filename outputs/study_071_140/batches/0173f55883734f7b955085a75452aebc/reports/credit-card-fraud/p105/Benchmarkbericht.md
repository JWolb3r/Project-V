# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.71625 | 0.99903 |
| 2 | credit-card-fraud | linear_svm | 42 | central | identity / 1 | 0.87487 | 0.99947 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.78952 | 0.99921 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.78952 | 0.99921 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.84467 | 0.99937 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 3 | credit-card-fraud | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.85578 | 0.99940 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.77164 | 0.99917 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.76450 | 0.99916 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.80891 | 0.99926 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 4 | credit-card-fraud | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 5 | credit-card-fraud | linear_svm | 123 | central | identity / 1 | 0.87487 | 0.99947 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79888 | 0.99925 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81801 | 0.99930 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.82415 | 0.99932 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.81801 | 0.99930 |
| 6 | credit-card-fraud | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 7 | credit-card-fraud | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.79226 | 0.99923 |
| 8 | credit-card-fraud | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.83897 | 0.99935 |
| 9 | credit-card-fraud | linear_svm | 456 | central | identity / 1 | 0.87487 | 0.99947 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.15861 | -0.00044 |
| 3 | backward_elimination | 5 | paired | -0.01909 | -0.00007 |
| 3 | best_party | 5 | paired | -0.01909 | -0.00007 |
| 3 | cost_aware | 5 | paired | -0.01909 | -0.00007 |
| 3 | diversity_selection | 5 | paired | -0.01909 | -0.00007 |
| 3 | dynamic_selection | 5 | paired | -0.08535 | -0.00026 |
| 3 | equal_weights | 5 | paired | -0.08535 | -0.00026 |
| 3 | exhaustive_selection | 5 | paired | -0.01909 | -0.00007 |
| 3 | forward_selection | 5 | paired | -0.01909 | -0.00007 |
| 3 | learned_weights | 5 | paired | -0.01909 | -0.00007 |
| 3 | stacking | 5 | paired | -0.03020 | -0.00011 |
| 3 | threshold | 5 | paired | -0.01909 | -0.00007 |
| 3 | top_k | 5 | paired | -0.01909 | -0.00007 |
| 4 | backward_elimination | 9 | paired | -0.03590 | -0.00012 |
| 4 | best_party | 9 | paired | -0.03590 | -0.00012 |
| 4 | cost_aware | 9 | paired | -0.03590 | -0.00012 |
| 4 | diversity_selection | 9 | paired | -0.03590 | -0.00012 |
| 4 | dynamic_selection | 9 | paired | -0.10323 | -0.00030 |
| 4 | equal_weights | 9 | paired | -0.11037 | -0.00032 |
| 4 | exhaustive_selection | 9 | paired | -0.03590 | -0.00012 |
| 4 | forward_selection | 9 | paired | -0.03590 | -0.00012 |
| 4 | learned_weights | 9 | paired | -0.03590 | -0.00012 |
| 4 | stacking | 9 | paired | -0.06596 | -0.00021 |
| 4 | threshold | 9 | paired | -0.03590 | -0.00012 |
| 4 | top_k | 9 | paired | -0.03590 | -0.00012 |
| 6 | backward_elimination | 2 | paired | -0.08261 | -0.00025 |
| 6 | best_party | 2 | paired | -0.08261 | -0.00025 |
| 6 | cost_aware | 2 | paired | -0.08261 | -0.00025 |
| 6 | diversity_selection | 2 | paired | -0.08261 | -0.00025 |
| 6 | dynamic_selection | 2 | paired | -0.08261 | -0.00025 |
| 6 | equal_weights | 2 | paired | -0.07599 | -0.00023 |
| 6 | exhaustive_selection | 2 | paired | -0.08261 | -0.00025 |
| 6 | forward_selection | 2 | paired | -0.08261 | -0.00025 |
| 6 | learned_weights | 2 | paired | -0.05686 | -0.00018 |
| 6 | stacking | 2 | paired | -0.05072 | -0.00016 |
| 6 | threshold | 2 | paired | -0.05686 | -0.00018 |
| 6 | top_k | 2 | paired | -0.08261 | -0.00025 |
| 7 | – | 2 | paired | -0.08261 | -0.00025 |
| 8 | – | 9 | paired | -0.03590 | -0.00012 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09039 | -0.00027 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03728 | -0.00012 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09057 | -0.00027 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.09237 | -0.00027 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04896 | -0.00016 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.03728 | -0.00012 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.04586 | -0.00015 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0123 | 0.0796 | – | – | – |
| 2 | – | – | 1.2862 | 0.0914 | – | – | – |
| 3 | – | – | 2.2295 | – | backward_elimination 0.0378, best_party 0.0351, cost_aware 0.0354, diversity_selection 0.0350, dynamic_selection 0.1098, equal_weights 0.1027, exhaustive_selection 0.0338, forward_selection 0.0323, learned_weights 0.0994, stacking 0.0934, threshold 0.0322, top_k 0.0309 | – | – |
| 4 | – | – | 2.2327 | – | backward_elimination 0.0344, best_party 0.0333, cost_aware 0.0340, diversity_selection 0.0326, dynamic_selection 0.1041, equal_weights 0.0945, exhaustive_selection 0.0326, forward_selection 0.0339, learned_weights 0.0950, stacking 0.0968, threshold 0.0337, top_k 0.0320 | – | – |
| 5 | – | – | 1.2071 | 0.0858 | – | – | – |
| 6 | – | – | 2.2306 | – | backward_elimination 0.0411, best_party 0.0334, cost_aware 0.0393, diversity_selection 0.0422, dynamic_selection 0.1342, equal_weights 0.1079, exhaustive_selection 0.0364, forward_selection 0.0371, learned_weights 0.1109, stacking 0.0987, threshold 0.0696, top_k 0.0352 | – | – |
| 7 | – | – | 0.0114 | 0.0780 | – | – | – |
| 8 | – | – | 0.0117 | 0.0797 | – | – | – |
| 9 | – | – | 1.2113 | 0.0943 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
