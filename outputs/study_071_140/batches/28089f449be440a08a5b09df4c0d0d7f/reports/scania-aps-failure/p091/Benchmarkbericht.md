# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | linear_svm | 456 | central | identity / 1 | 0.84802 | 0.98869 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82502 | 0.98738 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84182 | 0.98819 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84174 | 0.98813 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84704 | 0.98838 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84182 | 0.98819 |
| 2 | scania-aps-failure | linear_svm | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.84046 | 0.98787 |
| 3 | scania-aps-failure | linear_svm | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82166 | 0.98687 |
| 4 | scania-aps-failure | linear_svm | 123 | central | identity / 1 | 0.84557 | 0.98838 |
| 5 | scania-aps-failure | linear_svm | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81462 | 0.98662 |
| 6 | scania-aps-failure | linear_svm | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82845 | 0.98738 |
| 6 | scania-aps-failure | linear_svm | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82166 | 0.98687 |
| 6 | scania-aps-failure | linear_svm | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82166 | 0.98687 |
| 6 | scania-aps-failure | linear_svm | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82845 | 0.98738 |
| 6 | scania-aps-failure | linear_svm | 123 | party_local / dynamic_selection (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82150 | 0.98725 |
| 6 | scania-aps-failure | linear_svm | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82845 | 0.98738 |
| 6 | scania-aps-failure | linear_svm | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82845 | 0.98738 |
| 6 | scania-aps-failure | linear_svm | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82845 | 0.98738 |
| 6 | scania-aps-failure | linear_svm | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.83684 | 0.98787 |
| 6 | scania-aps-failure | linear_svm | 123 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82732 | 0.98744 |
| 6 | scania-aps-failure | linear_svm | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82845 | 0.98738 |
| 6 | scania-aps-failure | linear_svm | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82845 | 0.98738 |
| 7 | scania-aps-failure | linear_svm | 42 | central | identity / 1 | 0.84079 | 0.98819 |
| 8 | scania-aps-failure | linear_svm | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82836 | 0.98669 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / backward_elimination (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82836 | 0.98669 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82836 | 0.98669 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82836 | 0.98669 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82836 | 0.98669 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81188 | 0.98681 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81985 | 0.98694 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82836 | 0.98669 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82836 | 0.98669 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82786 | 0.98700 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / stacking | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82281 | 0.98687 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.81985 | 0.98694 |
| 9 | scania-aps-failure | linear_svm | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.82836 | 0.98669 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 7 | paired | -0.00033 | -0.00031 |
| 2 | best_party | 7 | paired | -0.00033 | -0.00031 |
| 2 | cost_aware | 7 | paired | -0.00033 | -0.00031 |
| 2 | diversity_selection | 7 | paired | -0.00033 | -0.00031 |
| 2 | dynamic_selection | 7 | paired | -0.01578 | -0.00081 |
| 2 | equal_weights | 7 | paired | +0.00103 | +0.00000 |
| 2 | exhaustive_selection | 7 | paired | -0.00033 | -0.00031 |
| 2 | forward_selection | 7 | paired | -0.00033 | -0.00031 |
| 2 | learned_weights | 7 | paired | +0.00095 | -0.00006 |
| 2 | stacking | 7 | paired | +0.00624 | +0.00019 |
| 2 | threshold | 7 | paired | +0.00103 | +0.00000 |
| 2 | top_k | 7 | paired | -0.00033 | -0.00031 |
| 3 | – | 4 | paired | -0.02392 | -0.00150 |
| 5 | – | 7 | paired | -0.02617 | -0.00156 |
| 6 | backward_elimination | 4 | paired | -0.01712 | -0.00100 |
| 6 | best_party | 4 | paired | -0.02392 | -0.00150 |
| 6 | cost_aware | 4 | paired | -0.02392 | -0.00150 |
| 6 | diversity_selection | 4 | paired | -0.01712 | -0.00100 |
| 6 | dynamic_selection | 4 | paired | -0.02408 | -0.00113 |
| 6 | equal_weights | 4 | paired | -0.01712 | -0.00100 |
| 6 | exhaustive_selection | 4 | paired | -0.01712 | -0.00100 |
| 6 | forward_selection | 4 | paired | -0.01712 | -0.00100 |
| 6 | learned_weights | 4 | paired | -0.00873 | -0.00050 |
| 6 | stacking | 4 | paired | -0.01825 | -0.00094 |
| 6 | threshold | 4 | paired | -0.01712 | -0.00100 |
| 6 | top_k | 4 | paired | -0.01712 | -0.00100 |
| 8 | – | 1 | paired | -0.01967 | -0.00200 |
| 9 | backward_elimination | 1 | paired | -0.01967 | -0.00200 |
| 9 | best_party | 1 | paired | -0.01967 | -0.00200 |
| 9 | cost_aware | 1 | paired | -0.01967 | -0.00200 |
| 9 | diversity_selection | 1 | paired | -0.01967 | -0.00200 |
| 9 | dynamic_selection | 1 | paired | -0.03614 | -0.00188 |
| 9 | equal_weights | 1 | paired | -0.02817 | -0.00175 |
| 9 | exhaustive_selection | 1 | paired | -0.01967 | -0.00200 |
| 9 | forward_selection | 1 | paired | -0.01967 | -0.00200 |
| 9 | learned_weights | 1 | paired | -0.02017 | -0.00169 |
| 9 | stacking | 1 | paired | -0.02521 | -0.00181 |
| 9 | threshold | 1 | paired | -0.02817 | -0.00175 |
| 9 | top_k | 1 | paired | -0.01967 | -0.00200 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01237 | -0.00110 |
| linear_svm | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02325 | -0.00169 |
| linear_svm | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01237 | -0.00110 |
| linear_svm | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01464 | -0.00127 |
| linear_svm | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01475 | -0.00092 |
| linear_svm | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01464 | -0.00127 |
| linear_svm | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01240 | -0.00085 |
| linear_svm | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01475 | -0.00092 |
| linear_svm | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01237 | -0.00110 |
| linear_svm | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00931 | -0.00075 |
| linear_svm | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02533 | -0.00127 |
| linear_svm | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01237 | -0.00110 |
| linear_svm | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01237 | -0.00110 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 42.2227 | 0.0750 | – | – | – |
| 2 | – | – | 13.8616 | – | backward_elimination 0.0467, best_party 0.0517, cost_aware 0.0915, diversity_selection 0.0438, dynamic_selection 0.0888, equal_weights 0.0864, exhaustive_selection 0.0443, forward_selection 0.0415, learned_weights 0.0729, stacking 0.0759, threshold 0.0703, top_k 0.0369 | – | – |
| 3 | – | – | 0.0097 | 0.0417 | – | – | – |
| 4 | – | – | 42.9569 | 0.0746 | – | – | – |
| 5 | – | – | 0.0099 | 0.0395 | – | – | – |
| 6 | – | – | 6.8003 | – | backward_elimination 0.0621, best_party 0.0299, cost_aware 0.0291, diversity_selection 0.0560, dynamic_selection 0.0567, equal_weights 0.0583, exhaustive_selection 0.0766, forward_selection 0.0623, learned_weights 0.0712, stacking 0.0623, threshold 0.0637, top_k 0.0710 | – | – |
| 7 | – | – | 42.2799 | 0.0749 | – | – | – |
| 8 | – | – | 0.0128 | 0.0889 | – | – | – |
| 9 | – | – | 15.0234 | – | backward_elimination 0.0325, best_party 0.0361, cost_aware 0.0364, diversity_selection 0.0353, dynamic_selection 0.0718, equal_weights 0.0732, exhaustive_selection 0.0319, forward_selection 0.0383, learned_weights 0.0630, stacking 0.0719, threshold 0.0659, top_k 0.0320 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
