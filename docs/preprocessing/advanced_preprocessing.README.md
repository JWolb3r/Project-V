# advanced_preprocessing.py – zusätzliche zentrale Vorverarbeitung

[Python-Quellcode](../../src/project_v/advanced_preprocessing.py) · [Unit-Tests](test_advanced_preprocessing.README.md) · [Integrationstests](test_advanced_integration.README.md)

## Ziel und Architektur

Das Modul erweitert die vorhandene spaltenweise Vorverarbeitung um vier optionale Schritte für Klassifikationsaufgaben. Es nutzt NumPy und scikit-learn, damit bestehende Modelladapter, Cross-Validation und Speicherung weiterverwendet werden können. Es ist eine zentrale sequenzielle Referenz, kein verteiltes VFL-Protokoll.

Ablauf: numerische Imputation → IQR-Clipping → Skalierung; kategorische Imputation → Encoding. Danach folgen optional Merkmalsauswahl, PCA, Resampling und Modellfit. Clipping ist in der numerischen Pipeline von [preprocessing.py](preprocessing.README.md) eingebunden. Die restlichen Stufen werden durch advanced_steps an den zentralen Adapter übergeben. Sämtliche Fitoperationen verwenden ausschließlich den jeweiligen Fitanteil; Validierung/Test werden nur transformiert.

## Konfiguration und öffentliche Funktionen

- ADVANCED_KEYS: die vier zusätzlichen Einstellungsnamen.
- advanced_enabled(settings): erkennt aktive Erweiterungen; class_imbalance = "none" allein zählt nicht als aktiv.
- validate_advanced(settings): validiert positive endliche IQR-Faktoren, positive ganzzahlige k-Werte, positive ganzzahlige PCA-Dimensionen oder Varianzanteile strikt zwischen 0 und 1 und erlaubte Samplingmethoden. Datenabhängige Grenzen werden erst beim Fit geprüft.
- advanced_steps(settings, estimator, seed, family): gibt die geordnete Liste der Schritte nach der spaltenweisen Vorbereitung zurück. Bei fehlenden Optionen bleibt nur der ursprüngliche Estimator übrig.

## 1. Ausreißerbehandlung: IQRClipper

**Was?** Numerische Extremwerte werden auf gelernte Grenzen begrenzt, ohne Zeilen zu löschen.

**Warum?** Extreme Werte können Skalierung und Modelle beeinflussen. Zeilenerhalt erleichtert spätere ID-Ausrichtung in VFL. Ein Ausreißer ist aber nicht automatisch ein Fehler.

**Wie?** fit berechnet je Spalte Q1 (25-%-Quantil), Q3 (75-%-Quantil) und IQR = Q3 − Q1 auf bereits imputierten Fitdaten. Grenzen: L = Q1 − Faktor × IQR; U = Q3 + Faktor × IQR. transform prüft Fitstatus und Spaltenzahl und verwendet numpy.clip mit denselben Grenzen. Bei IQR = 0 bleiben Werte absichtlich unbegrenzt, z. B. seltene legitime Ereignisse. Gelernt werden lower_, upper_ und n_features_in_. Beispiel: [0,1,2,3,4] ergibt Q1=1, Q3=3 und bei Faktor 1,5 Grenzen −2 und 6.

Grenzen: keine multivariate Ausreißererkennung; stark schiefe Verteilungen und Betrugsmerkmale brauchen eine fachliche Prüfung. Clipping nach Imputation kann Quantile beeinflussen.

## 2. Feature Selection: StrictSelectKBest

**Was?** Auswahl der k vorbereiteten Spalten mit den höchsten ANOVA-F-Werten (f_classif). Vorhandene Merkmale werden ausgewählt, nicht neu konstruiert.

**Warum?** Eine schnelle, modellunabhängige überwachte Referenz zur Reduktion der Eingabedimension. In VFL ist eine spätere blockweise Berechnung grundsätzlich möglich.

**Wie?** Für ein Merkmal x, k Klassen, N Beobachtungen, Gruppenmittelwert m_j, Gesamtmittelwert m und Gruppengröße n_j:

- SS_between = Summe über j von n_j × (m_j − m)².
- SS_within = Summe über j und i von (x_ij − m_j)².
- F = (SS_between / (k − 1)) / (SS_within / (N − k)).

Der Test vergleicht mittlere Streuung zwischen den Klassen mit mittlerer Streuung innerhalb der Klassen. Beispiel: Alter der Nichtkündiger [25,30,35,40,45], Kündiger [26,31,36,41,46]: F=0,04. Monatskosten [20,25,30,35,40] gegen [70,75,80,85,90]: F=100. Die Kosten rangieren höher. f_classif liefert auch p-Werte; die Implementierung verwendet keine Signifikanzschwelle, sondern die F-Rangfolge. StrictSelectKBest lehnt k größer als die vorbereitete Spaltenzahl ab. scores_, pvalues_ und get_support() machen die Auswahl nachvollziehbar. Gleichstände folgen der Bibliotheksimplementierung und sollten nicht als eindeutige Rangfolge interpretiert werden.

Grenzen: univariate Bewertung, keine Interaktionserkennung, redundante Merkmale möglich; konstante Merkmale können undefinierte Scores erzeugen. Klassische p-Wert-Interpretation setzt u. a. unabhängige Beobachtungen, normalverteilte Fehler und Varianzhomogenität voraus. Kodierte Einzelspalten eines Rohmerkmals können separat ausgewählt werden. Labels ausschließlich aus dem Fitanteil.

## 3. Dimensionsreduktion: PCA

**Was?** Erzeugt orthogonale Hauptkomponenten als Linearkombinationen der nach Auswahl verbleibenden Spalten.

**Warum?** Weniger Dimensionen, Erhalt möglichst großer Varianz und zentrale Vergleichsreferenz für spätere lokale/globale PCA.

**Wie?** scikit-learn PCA mit svd_solver="full": zentriert die Fitmatrix, zerlegt sie mittels SVD und lernt Projektionsrichtungen. pca_components=10 fordert zehn Komponenten; 0.95 wählt eine Dimension anhand des erklärten Varianzanteils. Komponenten, Mittelwerte und explained_variance_ratio_ werden im Pipelineobjekt gespeichert. transform verwendet dieselbe Projektion für neue Daten. Die Dimension ist durch die Form der Fitmatrix nach der Merkmalsauswahl begrenzt.

Grenzen: hohe Varianz ist nicht gleich hoher Vorhersagewert; die Komponenten sind schwerer interpretierbar; auch kodierte Kategorien können eingehen. Full-SVD kann bei sehr großen dichten Matrizen teuer werden. PCA zentriert selbst, skaliert aber nicht auf Einheitsvarianz; dafür ist die vorherige Skalierung zuständig.

## 4. Klassenungleichgewicht: resample_indices und ResampledClassifier

**Was?** Zufälliges Über- bzw. Untersampling für binäre und mehrklassige Daten.

**Warum?** Seltene Klassen sollen mehr Einfluss im Modellfit erhalten; die Wirkung auf Macro-F1 muss experimentell geprüft werden.

**Wie?** resample_indices gruppiert Zeilenpositionen nach np.unique(y). random_over behält alle Originale und zieht mit Zurücklegen zusätzliche Zeilen bis zur größten Klassengröße. random_under zieht ohne Zurücklegen bis zur kleinsten Klassengröße. Ein seeded NumPy-Generator mischt die Positionen. Bei 30:10 werden daraus 30:30 oder 10:10. Dieselben Positionen werden auf X und y angewendet. ResampledClassifier klont den Estimator und trainiert ihn auf den gezogenen Daten. predict_proba delegiert ohne Sampling, predict wählt das Maximum in classes_. Gespeichert werden sample_indices_, class_counts_before_, class_counts_after_, estimator_ und classes_.

Grenzen: Over kann Überanpassung und hohen Speicherbedarf verursachen, Under kann wertvolle Daten verwerfen. Klassenprior und Kalibrierung können sich ändern. Die intern kalibrierte lineare SVM ist mit Resampling gesperrt, damit Duplikate nicht in unterschiedliche Kalibrierungsfolds geraten. SMOTE und Klassengewichte sind noch nicht implementiert.

## Aufruf und spätere Vertikalisierung

    python -m project_v train --dataset breast-cancer-wisconsin --arm central --outlier-iqr-factor 1.5 --feature-selection-k 15 --pca-components 0.95 --class-imbalance random_over --search

Alle vier Optionen sind einzeln aktivierbar. Der obige Aufruf benötigt den lokalen Datensatz. Später: IQR lokal je Rohmerkmal; ANOVA mit gesicherten Klassenstatistiken und globalem Top-k; PCA lokal oder kooperativ mit Kreuzblockstatistiken; Sampling über gemeinsam festgelegte Sample-IDs, nicht über unabhängige lokale Ziehungen.

## Quellen und Prüfstatus

Bibliotheksreferenzen: [f_classif](https://scikit-learn.org/stable/modules/generated/sklearn.feature_selection.f_classif.html), [SelectKBest](https://scikit-learn.org/stable/modules/generated/sklearn.feature_selection.SelectKBest.html), [PCA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html), [Pipeline](https://scikit-learn.org/stable/modules/generated/sklearn.pipeline.Pipeline.html), [NumPy quantile](https://numpy.org/doc/stable/reference/generated/numpy.quantile.html). Diese Links sind weiterführende Dokumentation; die Beschreibung basiert auf dem Repository-Code.

Die zentrale Erweiterung ist implementiert. Die Dokumentation ist keine Abnahme: für den vollständigen Branch liegt hier kein verifiziertes Testprotokoll vor.
