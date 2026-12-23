# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33253 | 0.52569 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33253 | 0.52569 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33253 | 0.52569 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32597 | 0.55094 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24024 | 0.53983 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24501 | 0.54208 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33253 | 0.52569 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33253 | 0.52569 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30415 | 0.55358 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34335 | 0.55725 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30204 | 0.55128 |
| 1 | diabetes-130-us-hospitals | neural_network | 42 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33253 | 0.52569 |
| 2 | diabetes-130-us-hospitals | neural_network | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32975 | 0.54568 |
| 3 | diabetes-130-us-hospitals | neural_network | 456 | central | identity / 1 | 0.23448 | 0.54254 |
| 4 | diabetes-130-us-hospitals | neural_network | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23448 | 0.54254 |
| 5 | diabetes-130-us-hospitals | neural_network | 42 | central | identity / 1 | 0.23361 | 0.53944 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33757 | 0.54702 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33757 | 0.54702 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33757 | 0.54702 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33757 | 0.54702 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23605 | 0.54308 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.24786 | 0.54505 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33757 | 0.54702 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33757 | 0.54702 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.31861 | 0.55505 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.34012 | 0.55520 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.30746 | 0.55234 |
| 6 | diabetes-130-us-hospitals | neural_network | 456 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.33757 | 0.54702 |
| 7 | diabetes-130-us-hospitals | neural_network | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23361 | 0.53944 |
| 8 | diabetes-130-us-hospitals | neural_network | 123 | central | identity / 1 | 0.38678 | 0.58072 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / backward_elimination (selektierter Predictor) | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32975 | 0.54568 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / best_party | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32975 | 0.54568 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32975 | 0.54568 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32975 | 0.54568 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.23468 | 0.54326 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32975 | 0.54568 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32975 | 0.54568 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.26269 | 0.54578 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / stacking | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.27737 | 0.54800 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / threshold | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32975 | 0.54568 |
| 9 | diabetes-130-us-hospitals | neural_network | 123 | party_local / top_k | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 0.32975 | 0.54568 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 5 | paired | +0.09893 | -0.01375 |
| 1 | best_party | 5 | paired | +0.09893 | -0.01375 |
| 1 | cost_aware | 5 | paired | +0.09893 | -0.01375 |
| 1 | diversity_selection | 5 | paired | +0.09236 | +0.01150 |
| 1 | dynamic_selection | 5 | paired | +0.00663 | +0.00039 |
| 1 | equal_weights | 5 | paired | +0.01140 | +0.00264 |
| 1 | exhaustive_selection | 5 | paired | +0.09893 | -0.01375 |
| 1 | forward_selection | 5 | paired | +0.09893 | -0.01375 |
| 1 | learned_weights | 5 | paired | +0.07054 | +0.01414 |
| 1 | stacking | 5 | paired | +0.10974 | +0.01781 |
| 1 | threshold | 5 | paired | +0.06843 | +0.01184 |
| 1 | top_k | 5 | paired | +0.09893 | -0.01375 |
| 2 | – | 8 | paired | -0.05702 | -0.03504 |
| 4 | – | 3 | paired | +0.00000 | +0.00000 |
| 6 | backward_elimination | 3 | paired | +0.10309 | +0.00448 |
| 6 | best_party | 3 | paired | +0.10309 | +0.00448 |
| 6 | cost_aware | 3 | paired | +0.10309 | +0.00448 |
| 6 | diversity_selection | 3 | paired | +0.10309 | +0.00448 |
| 6 | dynamic_selection | 3 | paired | +0.00157 | +0.00054 |
| 6 | equal_weights | 3 | paired | +0.01339 | +0.00251 |
| 6 | exhaustive_selection | 3 | paired | +0.10309 | +0.00448 |
| 6 | forward_selection | 3 | paired | +0.10309 | +0.00448 |
| 6 | learned_weights | 3 | paired | +0.08413 | +0.01251 |
| 6 | stacking | 3 | paired | +0.10564 | +0.01266 |
| 6 | threshold | 3 | paired | +0.07298 | +0.00980 |
| 6 | top_k | 3 | paired | +0.10309 | +0.00448 |
| 7 | – | 5 | paired | +0.00000 | +0.00000 |
| 9 | backward_elimination | 8 | paired | -0.05702 | -0.03504 |
| 9 | best_party | 8 | paired | -0.05702 | -0.03504 |
| 9 | cost_aware | 8 | paired | -0.05702 | -0.03504 |
| 9 | diversity_selection | 8 | paired | -0.05702 | -0.03504 |
| 9 | dynamic_selection | 8 | paired | -0.15210 | -0.03746 |
| 9 | equal_weights | 8 | paired | -0.15210 | -0.03746 |
| 9 | exhaustive_selection | 8 | paired | -0.05702 | -0.03504 |
| 9 | forward_selection | 8 | paired | -0.05702 | -0.03504 |
| 9 | learned_weights | 8 | paired | -0.12409 | -0.03494 |
| 9 | stacking | 8 | paired | -0.10940 | -0.03272 |
| 9 | threshold | 8 | paired | -0.05702 | -0.03504 |
| 9 | top_k | 8 | paired | -0.05702 | -0.03504 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| neural_network | party_local / top_k | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04833 | -0.01477 |
| neural_network | party_local / stacking | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.03533 | -0.00075 |
| neural_network | label_holder_local | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.01901 | -0.01168 |
| neural_network | party_local / best_party | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04833 | -0.01477 |
| neural_network | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04797 | -0.01218 |
| neural_network | party_local / cost_aware | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04833 | -0.01477 |
| neural_network | party_local / diversity_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04614 | -0.00635 |
| neural_network | party_local / learned_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.01019 | -0.00276 |
| neural_network | party_local / forward_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04833 | -0.01477 |
| neural_network | party_local / threshold | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.02813 | -0.00447 |
| neural_network | party_local / equal_weights | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.04244 | -0.01077 |
| neural_network | party_local / backward_elimination | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04833 | -0.01477 |
| neural_network | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 5 / encoded_column / UNCONTROLLED | 3/3 | +0.04833 | -0.01477 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 330.5104 | – | backward_elimination 0.3373, best_party 0.2930, cost_aware 0.2405, diversity_selection 0.7372, dynamic_selection 1.7152, equal_weights 1.7179, exhaustive_selection 0.3880, forward_selection 0.3210, learned_weights 1.6324, stacking 1.6669, threshold 0.9358, top_k 0.3238 | 100360192 | – |
| 2 | – | – | 0.0405 | 0.3818 | – | 29593600 | – |
| 3 | – | – | 7.1896 | 0.6464 | – | – | – |
| 4 | – | – | 0.0571 | 0.5893 | – | 30900224 | – |
| 5 | – | – | 6.1611 | 0.6073 | – | – | – |
| 6 | – | – | 323.8838 | – | backward_elimination 0.3860, best_party 0.2809, cost_aware 0.2765, diversity_selection 0.2854, dynamic_selection 1.6546, equal_weights 1.4702, exhaustive_selection 0.4133, forward_selection 0.3822, learned_weights 1.4886, stacking 1.5872, threshold 0.9518, top_k 0.3273 | 93036544 | – |
| 7 | – | – | 0.0644 | 0.5738 | – | 29728768 | – |
| 8 | – | – | 271.8846 | 0.7130 | – | – | – |
| 9 | – | – | 114.6798 | – | backward_elimination 0.2939, best_party 0.3162, cost_aware 0.2909, diversity_selection 0.3916, dynamic_selection 1.5774, equal_weights 1.7569, exhaustive_selection 0.3367, forward_selection 0.3320, learned_weights 1.5556, stacking 1.5029, threshold 0.3875, top_k 0.3896 | 93200384 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
