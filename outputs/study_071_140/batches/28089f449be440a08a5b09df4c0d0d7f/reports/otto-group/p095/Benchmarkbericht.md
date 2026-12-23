# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | linear_svm | 42 | central | identity / 1 | 0.66428 | 0.75218 |
| 2 | otto-group | linear_svm | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60443 | 0.73602 |
| 2 | otto-group | linear_svm | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.57084 | 0.68891 |
| 2 | otto-group | linear_svm | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.57084 | 0.68891 |
| 2 | otto-group | linear_svm | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60443 | 0.73602 |
| 2 | otto-group | linear_svm | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.58060 | 0.73004 |
| 2 | otto-group | linear_svm | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60443 | 0.73602 |
| 2 | otto-group | linear_svm | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60443 | 0.73602 |
| 2 | otto-group | linear_svm | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60443 | 0.73602 |
| 2 | otto-group | linear_svm | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60313 | 0.73109 |
| 2 | otto-group | linear_svm | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66774 | 0.75283 |
| 2 | otto-group | linear_svm | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60443 | 0.73602 |
| 2 | otto-group | linear_svm | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.60443 | 0.73602 |
| 3 | otto-group | linear_svm | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59822 | 0.73723 |
| 3 | otto-group | linear_svm | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56824 | 0.68439 |
| 3 | otto-group | linear_svm | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59822 | 0.73723 |
| 3 | otto-group | linear_svm | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59822 | 0.73723 |
| 3 | otto-group | linear_svm | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.58765 | 0.73311 |
| 3 | otto-group | linear_svm | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59822 | 0.73723 |
| 3 | otto-group | linear_svm | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59822 | 0.73723 |
| 3 | otto-group | linear_svm | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59822 | 0.73723 |
| 3 | otto-group | linear_svm | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59834 | 0.73723 |
| 3 | otto-group | linear_svm | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.66695 | 0.75364 |
| 3 | otto-group | linear_svm | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59822 | 0.73723 |
| 3 | otto-group | linear_svm | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59822 | 0.73723 |
| 4 | otto-group | linear_svm | 456 | central | identity / 1 | 0.67085 | 0.75751 |
| 5 | otto-group | linear_svm | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56985 | 0.70386 |
| 6 | otto-group | linear_svm | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54288 | 0.69562 |
| 7 | otto-group | linear_svm | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.53347 | 0.68536 |
| 8 | otto-group | linear_svm | 123 | central | identity / 1 | 0.66232 | 0.75469 |
| 9 | otto-group | linear_svm | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59596 | 0.73626 |
| 9 | otto-group | linear_svm | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56985 | 0.70386 |
| 9 | otto-group | linear_svm | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56985 | 0.70386 |
| 9 | otto-group | linear_svm | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59596 | 0.73626 |
| 9 | otto-group | linear_svm | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.58520 | 0.73360 |
| 9 | otto-group | linear_svm | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59596 | 0.73626 |
| 9 | otto-group | linear_svm | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59596 | 0.73626 |
| 9 | otto-group | linear_svm | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59596 | 0.73626 |
| 9 | otto-group | linear_svm | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.58809 | 0.72746 |
| 9 | otto-group | linear_svm | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.65773 | 0.75339 |
| 9 | otto-group | linear_svm | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56985 | 0.70386 |
| 9 | otto-group | linear_svm | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59596 | 0.73626 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 1 | paired | -0.05985 | -0.01616 |
| 2 | best_party | 1 | paired | -0.09344 | -0.06327 |
| 2 | cost_aware | 1 | paired | -0.09344 | -0.06327 |
| 2 | diversity_selection | 1 | paired | -0.05985 | -0.01616 |
| 2 | dynamic_selection | 1 | paired | -0.08368 | -0.02214 |
| 2 | equal_weights | 1 | paired | -0.05985 | -0.01616 |
| 2 | exhaustive_selection | 1 | paired | -0.05985 | -0.01616 |
| 2 | forward_selection | 1 | paired | -0.05985 | -0.01616 |
| 2 | learned_weights | 1 | paired | -0.06115 | -0.02109 |
| 2 | stacking | 1 | paired | +0.00346 | +0.00065 |
| 2 | threshold | 1 | paired | -0.05985 | -0.01616 |
| 2 | top_k | 1 | paired | -0.05985 | -0.01616 |
| 3 | backward_elimination | 4 | paired | -0.07263 | -0.02028 |
| 3 | best_party | 4 | paired | -0.10262 | -0.07313 |
| 3 | cost_aware | 4 | paired | -0.07263 | -0.02028 |
| 3 | diversity_selection | 4 | paired | -0.07263 | -0.02028 |
| 3 | dynamic_selection | 4 | paired | -0.08320 | -0.02440 |
| 3 | equal_weights | 4 | paired | -0.07263 | -0.02028 |
| 3 | exhaustive_selection | 4 | paired | -0.07263 | -0.02028 |
| 3 | forward_selection | 4 | paired | -0.07263 | -0.02028 |
| 3 | learned_weights | 4 | paired | -0.07252 | -0.02028 |
| 3 | stacking | 4 | paired | -0.00390 | -0.00388 |
| 3 | threshold | 4 | paired | -0.07263 | -0.02028 |
| 3 | top_k | 4 | paired | -0.07263 | -0.02028 |
| 5 | – | 8 | paired | -0.09247 | -0.05082 |
| 6 | – | 4 | paired | -0.12798 | -0.06189 |
| 7 | – | 1 | paired | -0.13081 | -0.06682 |
| 9 | backward_elimination | 8 | paired | -0.06635 | -0.01842 |
| 9 | best_party | 8 | paired | -0.09247 | -0.05082 |
| 9 | cost_aware | 8 | paired | -0.09247 | -0.05082 |
| 9 | diversity_selection | 8 | paired | -0.06635 | -0.01842 |
| 9 | dynamic_selection | 8 | paired | -0.07712 | -0.02109 |
| 9 | equal_weights | 8 | paired | -0.06635 | -0.01842 |
| 9 | exhaustive_selection | 8 | paired | -0.06635 | -0.01842 |
| 9 | forward_selection | 8 | paired | -0.06635 | -0.01842 |
| 9 | learned_weights | 8 | paired | -0.07423 | -0.02723 |
| 9 | stacking | 8 | paired | -0.00459 | -0.00129 |
| 9 | threshold | 8 | paired | -0.09247 | -0.05082 |
| 9 | top_k | 8 | paired | -0.06635 | -0.01842 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| linear_svm | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.09618 | -0.06241 |
| linear_svm | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08133 | -0.02254 |
| linear_svm | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06628 | -0.01829 |
| linear_svm | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11709 | -0.05985 |
| linear_svm | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00168 | -0.00151 |
| linear_svm | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06930 | -0.02287 |
| linear_svm | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06628 | -0.01829 |
| linear_svm | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06628 | -0.01829 |
| linear_svm | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06628 | -0.01829 |
| linear_svm | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.07498 | -0.02909 |
| linear_svm | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06628 | -0.01829 |
| linear_svm | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.06628 | -0.01829 |
| linear_svm | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.08618 | -0.04479 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 16.4710 | 0.0464 | – | – | – |
| 2 | – | – | 9.2271 | – | backward_elimination 0.0492, best_party 0.0225, cost_aware 0.0211, diversity_selection 0.0415, dynamic_selection 0.0452, equal_weights 0.0636, exhaustive_selection 0.0521, forward_selection 0.0443, learned_weights 0.0726, stacking 0.0497, threshold 0.0515, top_k 0.0504 | – | – |
| 3 | – | – | 8.1215 | – | backward_elimination 0.0525, best_party 0.0241, cost_aware 0.0431, diversity_selection 0.0430, dynamic_selection 0.0445, equal_weights 0.0393, exhaustive_selection 0.0394, forward_selection 0.0389, learned_weights 0.0560, stacking 0.0401, threshold 0.0436, top_k 0.0414 | – | – |
| 4 | – | – | 12.2045 | 0.0426 | – | – | – |
| 5 | – | – | 0.0077 | 0.0310 | – | – | – |
| 6 | – | – | 0.0081 | 0.0375 | – | – | – |
| 7 | – | – | 0.0069 | 0.0308 | – | – | – |
| 8 | – | – | 13.9409 | 0.0427 | – | – | – |
| 9 | – | – | 8.0382 | – | backward_elimination 0.0396, best_party 0.0208, cost_aware 0.0203, diversity_selection 0.0387, dynamic_selection 0.0407, equal_weights 0.0385, exhaustive_selection 0.0389, forward_selection 0.0382, learned_weights 0.0383, stacking 0.0387, threshold 0.0201, top_k 0.0379 | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
