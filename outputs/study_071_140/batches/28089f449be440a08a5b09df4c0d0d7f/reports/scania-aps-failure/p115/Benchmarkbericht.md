# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76878 | 0.98388 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81241 | 0.98638 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79930 | 0.98538 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79930 | 0.98538 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81241 | 0.98638 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.76385 | 0.98450 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80077 | 0.98594 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81241 | 0.98638 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81241 | 0.98638 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82107 | 0.98687 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82952 | 0.98719 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80077 | 0.98594 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81696 | 0.98675 |
| 3 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 4 | scania-aps-failure | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.67898 | 0.98025 |
| 5 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 6 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 7 | scania-aps-failure | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.77929 | 0.98469 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79860 | 0.98569 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80977 | 0.98600 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80977 | 0.98600 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80977 | 0.98600 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.75208 | 0.98394 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79637 | 0.98575 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79860 | 0.98569 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80977 | 0.98600 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80759 | 0.98619 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.81425 | 0.98638 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79637 | 0.98575 |
| 8 | scania-aps-failure | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.79860 | 0.98569 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80263 | 0.98500 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80263 | 0.98500 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80263 | 0.98500 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80263 | 0.98500 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.75533 | 0.98400 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78890 | 0.98513 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80263 | 0.98500 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80263 | 0.98500 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80824 | 0.98619 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.82009 | 0.98650 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.78890 | 0.98513 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.80263 | 0.98500 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 5 | paired | -0.07679 | -0.00450 |
| 2 | backward_elimination | 6 | paired | -0.02838 | -0.00181 |
| 2 | best_party | 6 | paired | -0.04149 | -0.00281 |
| 2 | cost_aware | 6 | paired | -0.04149 | -0.00281 |
| 2 | diversity_selection | 6 | paired | -0.02838 | -0.00181 |
| 2 | dynamic_selection | 6 | paired | -0.07694 | -0.00369 |
| 2 | equal_weights | 6 | paired | -0.04002 | -0.00225 |
| 2 | exhaustive_selection | 6 | paired | -0.02838 | -0.00181 |
| 2 | forward_selection | 6 | paired | -0.02838 | -0.00181 |
| 2 | learned_weights | 6 | paired | -0.01972 | -0.00131 |
| 2 | stacking | 6 | paired | -0.01127 | -0.00100 |
| 2 | threshold | 6 | paired | -0.04002 | -0.00225 |
| 2 | top_k | 6 | paired | -0.02383 | -0.00144 |
| 4 | – | 6 | paired | -0.16181 | -0.00794 |
| 7 | – | 3 | paired | -0.06873 | -0.00400 |
| 8 | backward_elimination | 5 | paired | -0.04697 | -0.00269 |
| 8 | best_party | 5 | paired | -0.03580 | -0.00238 |
| 8 | cost_aware | 5 | paired | -0.03580 | -0.00238 |
| 8 | diversity_selection | 5 | paired | -0.03580 | -0.00238 |
| 8 | dynamic_selection | 5 | paired | -0.09349 | -0.00444 |
| 8 | equal_weights | 5 | paired | -0.04920 | -0.00262 |
| 8 | exhaustive_selection | 5 | paired | -0.04697 | -0.00269 |
| 8 | forward_selection | 5 | paired | -0.03580 | -0.00238 |
| 8 | learned_weights | 5 | paired | -0.03798 | -0.00219 |
| 8 | stacking | 5 | paired | -0.03132 | -0.00200 |
| 8 | threshold | 5 | paired | -0.04920 | -0.00262 |
| 8 | top_k | 5 | paired | -0.04697 | -0.00269 |
| 9 | backward_elimination | 3 | paired | -0.04540 | -0.00369 |
| 9 | best_party | 3 | paired | -0.04540 | -0.00369 |
| 9 | cost_aware | 3 | paired | -0.04540 | -0.00369 |
| 9 | diversity_selection | 3 | paired | -0.04540 | -0.00369 |
| 9 | dynamic_selection | 3 | paired | -0.09269 | -0.00469 |
| 9 | equal_weights | 3 | paired | -0.05913 | -0.00356 |
| 9 | exhaustive_selection | 3 | paired | -0.04540 | -0.00369 |
| 9 | forward_selection | 3 | paired | -0.04540 | -0.00369 |
| 9 | learned_weights | 3 | paired | -0.03979 | -0.00250 |
| 9 | stacking | 3 | paired | -0.02793 | -0.00219 |
| 9 | threshold | 3 | paired | -0.05913 | -0.00356 |
| 9 | top_k | 3 | paired | -0.04540 | -0.00369 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03653 | -0.00263 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08771 | -0.00427 |
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04090 | -0.00296 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04025 | -0.00273 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03873 | -0.00260 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03249 | -0.00200 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04945 | -0.00281 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02351 | -0.00173 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04945 | -0.00281 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04025 | -0.00273 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04090 | -0.00296 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.10244 | -0.00548 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.03653 | -0.00263 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.0067 | 0.0274 | – | – | – |
| 2 | – | – | 2.4209 | – | backward_elimination 0.0470, best_party 0.0180, cost_aware 0.0177, diversity_selection 0.0538, dynamic_selection 0.0884, equal_weights 0.0949, exhaustive_selection 0.0573, forward_selection 0.0945, learned_weights 0.1148, stacking 0.1094, threshold 0.1097, top_k 0.0652 | – | – |
| 3 | – | – | 39.6506 | 0.0668 | – | – | – |
| 4 | – | – | 0.0068 | 0.0296 | – | – | – |
| 5 | – | – | 41.8307 | 0.0681 | – | – | – |
| 6 | – | – | 42.5981 | 0.0826 | – | – | – |
| 7 | – | – | 0.0066 | 0.0266 | – | – | – |
| 8 | – | – | 1.9542 | – | backward_elimination 0.1246, best_party 0.0228, cost_aware 0.0196, diversity_selection 0.0199, dynamic_selection 0.0969, equal_weights 0.0832, exhaustive_selection 0.0683, forward_selection 0.0168, learned_weights 0.0771, stacking 0.0806, threshold 0.0765, top_k 0.0628 | – | – |
| 9 | – | – | 2.2751 | – | backward_elimination 0.0166, best_party 0.0169, cost_aware 0.0178, diversity_selection 0.0176, dynamic_selection 0.0791, equal_weights 0.0777, exhaustive_selection 0.0162, forward_selection 0.0158, learned_weights 0.0773, stacking 0.0762, threshold 0.0763, top_k 0.0157 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
