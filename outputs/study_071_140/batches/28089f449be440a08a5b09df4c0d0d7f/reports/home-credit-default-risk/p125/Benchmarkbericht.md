# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | home-credit-default-risk | xgboost | 456 | central | identity / 1 | 0.49534 | 0.91974 |
| 2 | home-credit-default-risk | xgboost | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48177 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48177 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48177 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48177 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47897 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48177 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48177 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47958 | 0.91929 |
| 2 | home-credit-default-risk | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51937 | 0.91896 |
| 2 | home-credit-default-risk | xgboost | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 2 | home-credit-default-risk | xgboost | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48177 | 0.91929 |
| 3 | home-credit-default-risk | xgboost | 123 | central | identity / 1 | 0.49640 | 0.91960 |
| 4 | home-credit-default-risk | xgboost | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48436 | 0.91932 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48436 | 0.91932 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48436 | 0.91932 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48436 | 0.91932 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48436 | 0.91932 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48436 | 0.91932 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48436 | 0.91932 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47937 | 0.91927 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.51959 | 0.91880 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47937 | 0.91926 |
| 5 | home-credit-default-risk | xgboost | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48436 | 0.91932 |
| 6 | home-credit-default-risk | xgboost | 42 | central | identity / 1 | 0.49705 | 0.91939 |
| 7 | home-credit-default-risk | xgboost | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48218 | 0.91930 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48277 | 0.91930 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48277 | 0.91930 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48277 | 0.91930 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48277 | 0.91930 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48277 | 0.91930 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48277 | 0.91930 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47917 | 0.91929 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.52005 | 0.91943 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.47938 | 0.91929 |
| 8 | home-credit-default-risk | xgboost | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48277 | 0.91930 |
| 9 | home-credit-default-risk | xgboost | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.48277 | 0.91930 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 3 | paired | -0.01463 | -0.00031 |
| 2 | best_party | 3 | paired | -0.01463 | -0.00031 |
| 2 | cost_aware | 3 | paired | -0.01463 | -0.00031 |
| 2 | diversity_selection | 3 | paired | -0.01463 | -0.00031 |
| 2 | dynamic_selection | 3 | paired | -0.01743 | -0.00033 |
| 2 | equal_weights | 3 | paired | -0.01703 | -0.00033 |
| 2 | exhaustive_selection | 3 | paired | -0.01463 | -0.00031 |
| 2 | forward_selection | 3 | paired | -0.01463 | -0.00031 |
| 2 | learned_weights | 3 | paired | -0.01682 | -0.00031 |
| 2 | stacking | 3 | paired | +0.02297 | -0.00063 |
| 2 | threshold | 3 | paired | -0.01703 | -0.00033 |
| 2 | top_k | 3 | paired | -0.01463 | -0.00031 |
| 4 | – | 6 | paired | -0.01269 | -0.00007 |
| 5 | backward_elimination | 6 | paired | -0.01269 | -0.00007 |
| 5 | best_party | 6 | paired | -0.01269 | -0.00007 |
| 5 | cost_aware | 6 | paired | -0.01269 | -0.00007 |
| 5 | diversity_selection | 6 | paired | -0.01269 | -0.00007 |
| 5 | dynamic_selection | 6 | paired | -0.01788 | -0.00011 |
| 5 | equal_weights | 6 | paired | -0.01768 | -0.00013 |
| 5 | exhaustive_selection | 6 | paired | -0.01269 | -0.00007 |
| 5 | forward_selection | 6 | paired | -0.01269 | -0.00007 |
| 5 | learned_weights | 6 | paired | -0.01768 | -0.00011 |
| 5 | stacking | 6 | paired | +0.02254 | -0.00059 |
| 5 | threshold | 6 | paired | -0.01768 | -0.00013 |
| 5 | top_k | 6 | paired | -0.01269 | -0.00007 |
| 7 | – | 3 | paired | -0.01422 | -0.00029 |
| 8 | backward_elimination | 1 | paired | -0.01257 | -0.00044 |
| 8 | best_party | 1 | paired | -0.01257 | -0.00044 |
| 8 | cost_aware | 1 | paired | -0.01257 | -0.00044 |
| 8 | diversity_selection | 1 | paired | -0.01257 | -0.00044 |
| 8 | dynamic_selection | 1 | paired | -0.01616 | -0.00046 |
| 8 | equal_weights | 1 | paired | -0.01596 | -0.00046 |
| 8 | exhaustive_selection | 1 | paired | -0.01257 | -0.00044 |
| 8 | forward_selection | 1 | paired | -0.01257 | -0.00044 |
| 8 | learned_weights | 1 | paired | -0.01616 | -0.00046 |
| 8 | stacking | 1 | paired | +0.02472 | -0.00031 |
| 8 | threshold | 1 | paired | -0.01596 | -0.00046 |
| 8 | top_k | 1 | paired | -0.01257 | -0.00044 |
| 9 | – | 1 | paired | -0.01257 | -0.00044 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01329 | -0.00027 |
| xgboost | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01689 | -0.00030 |
| xgboost | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01329 | -0.00027 |
| xgboost | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01329 | -0.00027 |
| xgboost | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01689 | -0.00029 |
| xgboost | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.02341 | -0.00051 |
| xgboost | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01689 | -0.00030 |
| xgboost | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01316 | -0.00027 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01716 | -0.00030 |
| xgboost | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01329 | -0.00027 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01329 | -0.00027 |
| xgboost | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01329 | -0.00027 |
| xgboost | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.01329 | -0.00027 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 8.8126 | 0.3557 | – | – | – |
| 2 | – | – | 7.2021 | – | backward_elimination 0.2457, best_party 0.2537, cost_aware 0.2275, diversity_selection 0.2310, dynamic_selection 0.4107, equal_weights 0.4535, exhaustive_selection 0.2460, forward_selection 0.2454, learned_weights 0.5063, stacking 0.4603, threshold 0.4253, top_k 0.2303 | – | – |
| 3 | – | – | 8.5009 | 0.3267 | – | – | – |
| 4 | – | – | 0.0215 | 0.3419 | – | – | – |
| 5 | – | – | 7.2201 | – | backward_elimination 0.2367, best_party 0.3480, cost_aware 0.2377, diversity_selection 0.2309, dynamic_selection 0.4585, equal_weights 0.4604, exhaustive_selection 0.2161, forward_selection 0.2186, learned_weights 0.4212, stacking 0.4119, threshold 0.4581, top_k 0.2285 | – | – |
| 6 | – | – | 8.4767 | 0.3292 | – | – | – |
| 7 | – | – | 0.0215 | 0.3095 | – | – | – |
| 8 | – | – | 7.1518 | – | backward_elimination 0.2323, best_party 0.2133, cost_aware 0.2079, diversity_selection 0.2146, dynamic_selection 0.4613, equal_weights 0.4914, exhaustive_selection 0.2132, forward_selection 0.2285, learned_weights 0.4168, stacking 0.4101, threshold 0.4085, top_k 0.2083 | – | – |
| 9 | – | – | 0.0185 | 0.2874 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
