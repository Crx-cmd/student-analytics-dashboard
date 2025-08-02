# 📊 Student Performance Analytics Dashboard

Ein umfassendes Streamlit-Dashboard zur Echtzeit-Analyse von Studentenleistungsdaten aus einer PostgreSQL-Datenbank mit erweiterten deskriptiven Statistiken und Machine Learning-Vorhersagen.

## 🚀 Features

- **Echtzeit-Datenverbindung** zu PostgreSQL
- **Umfassende deskriptive Statistiken** und Visualisierungen
- **Machine Learning Vorhersagen** für Exam_Score basierend auf 19 Faktoren
- **Interaktives Dashboard** mit Streamlit
- **Automatische Datenaktualisierung**
- **Faktor-Analyse** für Studentenleistung
- **Vergleichsanalysen** zwischen verschiedenen Gruppen

## 📋 Voraussetzungen

- Python 3.8+
- PostgreSQL Datenbank
- Studentenleistungsdaten in der `students_performance` Tabelle

## 🛠️ Installation

1. Repository klonen:
```bash
git clone https://github.com/IhrUsername/student-performance-analytics.git
cd student-performance-analytics
```

2. Virtual Environment erstellen:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# oder
venv\Scripts\activate  # Windows
```

3. Dependencies installieren:
```bash
pip install -r requirements.txt
```

4. Umgebungsvariablen konfigurieren:
```bash
cp .env.example .env
# .env Datei mit Ihren Datenbankdaten anpassen
```

## 🗄️ Datenbankstruktur

Das System arbeitet mit der folgenden Tabellenstruktur:

```sql
CREATE TABLE students_performance (
    Hours_Studied INTEGER,
    Attendance INTEGER,
    Parental_Involvement VARCHAR(20),
    Access_to_Resources VARCHAR(20),
    Extracurricular_Activities VARCHAR(20),
    Sleep_Hours INTEGER,
    Previous_Scores INTEGER,
    Motivation_Level VARCHAR(10),
    Internet_Access VARCHAR(5),
    Tutoring_Sessions INTEGER,
    Family_Income VARCHAR(20),
    Teacher_Quality VARCHAR(20),
    School_Type VARCHAR(20),
    Peer_Influence VARCHAR(20),
    Physical_Activity INTEGER,
    Learning_Disabilities VARCHAR(20),
    Parental_Education_Level VARCHAR(20),
    Distance_from_Home VARCHAR(20),
    Gender VARCHAR(20),
    Exam_Score INTEGER
);
```

### Optional: ID-Spalte hinzufügen
```sql
ALTER TABLE students_performance ADD COLUMN id SERIAL PRIMARY KEY;
ALTER TABLE students_performance ADD COLUMN created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP;
```

## 🚀 Anwendung starten

```bash
streamlit run app.py
```

Die Anwendung ist dann unter `http://localhost:8501` erreichbar.

## 📊 Dashboard-Bereiche

### 1. 🏠 Haupt-Dashboard
- Übersicht aller wichtigen Metriken
- Echtzeit-Statistiken
- Schnelle Einblicke in die Daten

### 2. 📈 Deskriptive Analyse
- **Leistungsverteilungen**: Histogramme und Box-Plots
- **Korrelationsanalyse**: Heatmaps zwischen allen Faktoren  
- **Kategorische Analysen**: Vergleiche nach Geschlecht, Schultyp, etc.
- **Zeitreihenanalyse**: Trends über Zeit
- **Faktor-Impact-Analyse**: Welche Faktoren beeinflussen die Leistung am stärksten

### 3. 🤖 ML Vorhersagen
- **Exam_Score Vorhersage** basierend auf allen 19 Input-Faktoren
- **Feature Importance** Analyse
- **Model Performance** Metriken
- **Interaktive Vorhersage** mit Eingabeformular

### 4. 🔍 Detailanalysen
- **Gruppenvergleiche**: Leistung nach verschiedenen Kategorien
- **Outlier-Detection**: Identifikation ungewöhnlicher Datenpunkte
- **Faktor-Kombinationen**: Analyse von Faktor-Interaktionen

## 📁 Projektstruktur

```
student-performance-analytics/
├── app.py                 # Hauptanwendung
├── database/
│   ├── __init__.py
│   ├── connection.py      # Datenbankverbindung
│   └── queries.py         # SQL Queries
├── ml/
│   ├── __init__.py
│   ├── model.py           # ML Model Training/Prediction
│   └── preprocessing.py   # Datenvorverarbeitung
├── utils/
│   ├── __init__.py
│   └── helpers.py         # Hilfsfunktionen & Visualisierungen
├── config/
│   ├── __init__.py
│   └── settings.py        # Konfigurationseinstellungen
├── sample_data/
│   └── sample_students.sql # Beispieldaten zum Testen
├── requirements.txt       # Python Dependencies
├── .env.example          # Beispiel Umgebungsvariablen
├── .gitignore           # Git Ignore Datei
├── setup.py             # Setup Script
└── README.md            # Diese Datei
```

## ⚙️ Konfiguration

### Umgebungsvariablen (.env)

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=student_performance_db
DB_USER=your_username
DB_PASSWORD=your_password
REFRESH_INTERVAL=30
```

## 📈 Analysefunktionen

### Deskriptive Statistiken
- Verteilungsanalysen aller numerischen Variablen
- Kategorische Häufigkeitsanalysen
- Korrelationsmatrizen
- Quartilsanalysen

### Machine Learning Features
- **Random Forest Regressor** für Exam_Score Vorhersage
- **Feature Engineering** für kategorische Variablen
- **Cross-Validation** für Modellvalidierung
- **Hyperparameter Tuning** (optional)

### Visualisierungen
- Interaktive Plotly Charts
- Heatmaps für Korrelationen
- Box-Plots für Gruppenvergleiche
- Scatter-Plots für Beziehungsanalysen
- Histogramme für Verteilungen

## 🔧 Erweiterte Features

### Echtzeit-Updates
- Automatische Datenaktualisierung alle 30 Sekunden
- Live-Dashboard mit aktuellen Statistiken
- Benachrichtigungen bei neuen Daten

### Export-Funktionen
- CSV-Export der analysierten Daten
- PDF-Reports der Analysen
- Modell-Export für externe Nutzung

### Filteroptionen
- Zeitraumfilter
- Kategorische Filter (Geschlecht, Schultyp, etc.)
- Leistungsbereich-Filter
- Mehrfachauswahl möglich

## 🧪 Beispieldaten

Das Repository enthält Beispieldaten zum Testen:

```bash
# Beispieldaten in die Datenbank laden
psql -d student_performance_db -f sample_data/sample_students.sql
```

## 📊 Key Performance Indicators (KPIs)

Das Dashboard verfolgt folgende KPIs:
- Durchschnittliche Exam_Score
- Verteilung nach Geschlecht
- Auswirkung von Lernstunden auf Leistung
- Korrelation zwischen Anwesenheit und Erfolg
- Einfluss von Tutoring_Sessions
- Familie und sozioökonomische Faktoren

## 🤝 Beitragen

1. Fork des Repositories
2. Feature Branch erstellen (`git checkout -b feature/NeueAnalyse`)
3. Änderungen committen (`git commit -m 'Add neue Analysefunktion'`)
4. Branch pushen (`git push origin feature/NeueAnalyse`)
5. Pull Request öffnen

## 📝 License

Dieses Projekt steht unter der MIT License.

## 🆘 Support & Dokumentation

- **Issues**: GitHub Issues für Bugs und Feature Requests
- **Diskussionen**: GitHub Discussions für allgemeine Fragen
- **Wiki**: Detaillierte Dokumentation im GitHub Wiki

## 🔗 Weiterführende Links

- [Streamlit Dokumentation](https://docs.streamlit.io/)
- [PostgreSQL Dokumentation](https://www.postgresql.org/docs/)
- [Scikit-learn Dokumentation](https://scikit-learn.org/stable/)
- [Plotly Dokumentation](https://plotly.com/python/)

---

**Entwickelt für die Analyse von Studentenleistungen mit Fokus auf datengetriebene Entscheidungen im Bildungswesen.**
