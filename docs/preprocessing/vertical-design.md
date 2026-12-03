# Vertikales Preprocessing – Konfigurations- und Forschungsentwurf

Status: Spalten-Overrides sind implementiert; vertikale Ausführung und deren Konfigurationsblock bleiben Diskussionsentwurf. Stand des Codes: Branch Joel/Preprocessing, Basiscommit 332fd6f. [TOML-Ausschnitt](vertical-preprocessing.example.toml) ist syntaktisches Beispiel, kein vom aktuellen Parser akzeptiertes Experimentprofil.

## Ziel und Abgrenzung

Vertical Federated Learning (VFL) verteilt Merkmale derselben ausgerichteten Beobachtungen auf Parteien; nur der Labelhalter besitzt regulär die Zielvariable. Horizontal verteilt Beobachtungen mit vergleichbaren Merkmalen. Sequenziell/parallel beschreibt unabhängig davon die Ausführung. Wir wollen den Effekt der Datenverteilung, algorithmischer Änderungen und Parallelisierung auf Preprocessing und spätere Modellqualität getrennt messen. Eine lokale Klartextsimulation ist weder kryptografisch geschützt noch echte Netzwerkkommunikation.

## TOML-Vertrag (Vorschlag)

Bestehende Dataset-Verträge unter profiles/datasets bleiben unverändert. Experimentprofile können Methoden und Parameter überschreiben. Die bestehenden flachen dataset.preprocessing-Schlüssel (Imputation, Skalierung, Encoding, outlier_iqr_factor, feature_selection_k, pca_components, class_imbalance) bleiben erhalten. Nicht gesetzte optionale Verfahren sind deaktiviert. Die aktuell implementierten neuen Verfahren sind nur für zentrale Arme freigegeben.

Implementierte Tabelle dataset.preprocessing.columns.<Rohmerkmal>: individuell erlaubte Imputation/Füllwert, Skalierung, Encoding, Ausreißermethode/Faktor; nur deklarierte Rohspalten, typgerechte Optionen, Ordinal-Reihenfolge konsistent. Priorität: explizite Spaltenoption > Datensatzoption > bestehender Standard. Spalten-Overrides gelten vor der Kodierung und folgen dem Rohmerkmal bei der Partitionierung. PCA, ANOVA-Auswahl und Sampling bleiben globale bzw. parteibezogene Schritte, keine Rohspalten-Overrides. outlier_method="none" deaktiviert ein geerbtes Clipping; "iqr" aktiviert es, Faktor explizit oder geerbt, sonst 1.5. Ein Faktor bei explizit "none" ist ungültig. CLI-Overrides ändern die Datensatzstandards, nicht explizite Spaltenregeln. IQR lässt sich mit outlier_method bzw. --outlier-method deaktivieren; explizite Spaltenregeln bleiben vorrangig. Das Abschalten geerbter PCA-/Top-k-Optionen über CLI bleibt offen.

Neue Tabelle preprocessing_execution auf Experimentebene:

| Schlüssel | Werte / Semantik |
|---|---|
| partitioned_mode | central (bisheriger Fit vor Partitionierung, Standard für alte Profile), vertical (eigene Fits auf Rohblöcken). Zentrale Trainingsarme bleiben zentrale Referenz. |
| execution | sequential (Standard) oder parallel (später); betrifft lokale Fits. |
| workers | positive Zahl; nur parallel; tatsächliche Worker und CPU-Threads protokollieren. |
| feature_selection_scope | global oder local; nur relevant wenn feature_selection_k gesetzt. Global ist k insgesamt; local ist k pro Partei. Lokale k-Grenzen prüfen; keine stille Kürzung. |
| pca_scope | global oder local; nur relevant bei pca_components. Lokal bedeutet Anzahl/Varianzanteil je Partei, nicht globales Budget. Globale VFL-PCA ist eigenes späteres Verfahren. |
| label_access | holder_only (Standard) oder shared_fit_labels (explizite Klartextsimulation, nur Fitlabels). Kein geschütztes Protokoll durch diese Option. |

Diese Felder sind Vorschläge, keine verfügbaren CLI-Optionen. Nicht implementierte Kombinationen sollen vor dem Training abgelehnt werden. Für globales Top-k, das eine Partei leert, zunächst klarer Fehler statt heimlicher Mindestquote. Globales Top-k ist mit identischer Score-, NaN- und Tie-Behandlung zentral vergleichbar; lokales Top-k ist eine andere Methode. Für lokalen k und lokale PCA können unterschiedliche Featurebudgets entstehen, die beim Vergleich kontrolliert werden müssen. Feature Selection und PCA sollen unabhängig aktivierbar sein.

Die effektive Konfiguration gehört in RunSpec, Manifest, Laufidentität und relevante Caches. Auch Rohdatenzuordnung, Fit-/Fold-IDs, Transformationszustände, Reihenfolge und Samplingplan müssen reproduzierbar bleiben. Bestehende Profile und Standardpfade dürfen sich nicht unbeabsichtigt ändern. Bei HPO jede lernende Operation nur mit den inneren Fitdaten trainieren; nach Auswahl finale Fits auf den äußeren Fitdaten. Validierung, Selektion und Test behalten ihre ursprünglichen IDs und Klassenverteilung.

## Implementierungsschritte (zu diskutieren)

1. Zentrale Referenz verifizieren und Schema für Spalten-Overrides implementieren, mit Regressionstests.
2. Rohmerkmale vor lokaler Vorverarbeitung eindeutig zuordnen. Zunächst raw_feature_group und RANDOM/SEQUENTIAL/SEMANTIC, keine geteilten One-Hot-Ursprünge. Für statistische Partitionsstrategien zentrale Fit-only-Planung als separat gekennzeichnete Vorbereitungsphase beibehalten oder später kooperativ ersetzen; zentrale Diagnostik ebenfalls separat ausweisen.
3. Jede Partei erhält eigene ColumnPreparation und lernt Imputation, Encoding, Skalierung und IQR-Grenzen nur aus eigenen Rohdaten und ausgerichteten Fit-IDs. Keine globale Fitmatrix an den lokalen Fit übergeben. Vergleich mit zentraler Referenz für identische Zuordnung.
4. ANOVA: zuerst Klartext mit explizit freigegebenen Fitlabels; lokale Scores und globales Top-k ohne Übermittlung der Rohmerkmale im simulierten Schnittstellenvertrag. Später geschützte Berechnung der klassenspezifischen Statistiken und Auswahl untersuchen. holder_only ohne geschütztes Verfahren muss nicht verfügbare supervised Auswahl ablehnen.
5. PCA: lokale PCA je Partei; globale PCA mit kooperativer Kovarianz/Gram-Berechnung und verteilter Projektion als separate Erweiterung. Globale Komponenten haben keinen eindeutigen Rohmerkmal-Ursprung; dafür ist ein eigener Lineage-/Modelladaptervertrag nötig. Lokale PCA ist nicht mathematisch gleich der zentralen globalen PCA.
6. Class Imbalance: Labelhalter erstellt gemeinsamen Samplingplan auf Fit-IDs. Alle Parteien nutzen identische Reihenfolge und neue eindeutige Trainingsinstanz-IDs bei Duplikaten. Original-IDs und Zuordnung nachvollziehbar halten, keine Veränderung von Validierung/Test. Samplingplan kann Klasseninformationen verraten; nicht als geschütztes Verfahren bezeichnen.
7. Parallelisierung erst nach sequenzieller Ergebnisprüfung; separate Prozesse mit festgelegten CPU-Ressourcen, deterministische Ergebnissammlung. Lokale Prozesse allein sind keine Sicherheitsgrenze gegen einen Koordinator mit Gesamtdatenzugriff.
8. Kontrollierte Benchmarks: gleiche Daten, Fit-IDs, Zuordnung, Seeds, Methoden und Ressourcen; stufenweise Abweichungen separat vergleichen. Laufzeit pro Phase und Partei, Walltime, CPU, Spitzen-RSS und Prozessstart/IPC messen. Simulierte IPC-Bytes von realem Netzwerkverkehr unterscheiden. Macro-F1 und ergänzende Metriken auf unverändertem Testsplit berichten; insbesondere Minderheitsklassen betrachten.

## Forschungsentscheidung

Vorgeschlagener Mindestumfang: vertikale sequenzielle Simulation mit echten lokalen Fits, globaler ANOVA-Auswahl in Klartext, koordinierter Samplinglogik und lokaler PCA, danach Parallelisierung. Ergebnisgleichheit bei spaltenweisen Verfahren, globaler ANOVA und identischem Samplingplan prüfen; lokale PCA als eigenständige Methode bewerten. Geschützte Protokolle und globale kooperative PCA separat priorisieren. Noch nicht entschieden ist, ob reale getrennte Rechner, ein Sicherheitsmodell und kryptografische Verfahren Teil des verpflichtenden Forschungsumfangs werden.

## Implementierungsfortschritt

Lokale PCA und lokale ANOVA mit proportionalem ganzzahligem Gesamtbudget (mindestens eine Ausgabe pro Partei), sequenziellen oder parallelen Fits und explizitem Benchmark-Join sind nun als eigenständige API verfügbar. Siehe [vertical_preprocessing.py](vertical_preprocessing.README.md). Die frühere Idee eines lokalen k pro Partei wurde für den ersten fairen Vergleich durch das Gesamtbudget ersetzt; ein lokaler Varianzanteil bleibt bei PCA möglich. Die TOML-Ausführungsoptionen und Hauptpipeline sind weiterhin nicht angebunden.
