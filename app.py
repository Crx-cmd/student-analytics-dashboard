import streamlit as st
import pandas as pd
import plotly.express as px
import time
import numpy as np

# Import custom modules
from database.queries import StudentPerformanceQueries
from ml.model import StudentPerformancePredictor
from utils.helpers import *
from config.settings import settings

# Page configuration
st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin-bottom: 2rem;
        border-radius: 10px;
    }
    .metric-container {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
    }
    .sidebar-content {
        background: #f1f3f4;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
@st.cache_resource
def init_database():
    return StudentPerformanceQueries()

@st.cache_resource  
def init_ml_model():
    return StudentPerformancePredictor()

# Main header
st.markdown("""
<div class="main-header">
    <h1>🎓 Student Performance Analytics Dashboard</h1>
    <p>Umfassende Analyse von Studentenleistungen mit Machine Learning</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🎛️ Navigation")
st.sidebar.markdown("---")

# Page selection
page = st.sidebar.selectbox(
    "Seite auswählen:",
    ["🏠 Dashboard", "📊 Deskriptive Analyse", "🤖 ML Vorhersagen", "🔍 Detailanalysen"]
)

# Auto-refresh option
auto_refresh = st.sidebar.checkbox("🔄 Auto-Refresh aktivieren", value=False)
if auto_refresh:
    auto_refresh_indicator(settings.REFRESH_INTERVAL)

# Database connection test
db_queries = init_database()
ml_model = init_ml_model()

# Test database connection
if st.sidebar.button("🔌 Datenbankverbindung testen"):
    if db_queries.db.test_connection():
        st.sidebar.success("✅ Verbindung erfolgreich!")
    else:
        st.sidebar.error("❌ Verbindung fehlgeschlagen!")

st.sidebar.markdown("---")

# Load data
@st.cache_data(ttl=60)  # Cache for 60 seconds
def load_data():
    return db_queries.get_all_students(limit=settings.MAX_ROWS_DISPLAY)

# Main content based on page selection
if page == "🏠 Dashboard":
    st.header("📈 Übersicht")
    
    # Load data
    with st.spinner("Lade Daten..."):
        data = load_data()
        stats = db_queries.get_basic_statistics()
    
    if data.empty:
        st.error("❌ Keine Daten in der Datenbank gefunden. Bitte überprüfen Sie die Datenbankverbindung.")
        st.stop()
    
    # Display KPIs
    display_kpi_metrics(stats)
    
    st.markdown("---")
    
    # Main charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Prüfungsergebnisse Verteilung")
        fig_dist = create_exam_score_distribution(data)
        st.plotly_chart(fig_dist, use_container_width=True)
    
    with col2:
        st.subheader("🔗 Korrelationsanalyse")
        fig_corr = create_correlation_heatmap(data)
        st.plotly_chart(fig_corr, use_container_width=True)
    
    # Additional insights
    st.subheader("🎯 Schnelle Einblicke")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        gender_stats = db_queries.get_performance_by_gender()
        if not gender_stats.empty:
            st.write("**Leistung nach Geschlecht:**")
            st.dataframe(gender_stats, use_container_width=True)
    
    with col2:
        school_stats = db_queries.get_performance_by_school_type()
        if not school_stats.empty:
            st.write("**Leistung nach Schultyp:**")
            st.dataframe(school_stats, use_container_width=True)
    
    with col3:
        tutoring_stats = db_queries.get_tutoring_impact()
        if not tutoring_stats.empty:
            st.write("**Nachhilfe-Einfluss:**")
            st.dataframe(tutoring_stats, use_container_width=True)
    
    # Recent data info
    st.markdown("---")
    st.info(f"📅 Letzte Aktualisierung: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    st.info(f"📊 Datensätze gesamt: {len(data):,}")

elif page == "📊 Deskriptive Analyse":
    st.header("📊 Detaillierte Deskriptive Analyse")
    
    # Load data
    data = load_data()
    
    if data.empty:
        st.error("❌ Keine Daten verfügbar.")
        st.stop()
    
    # Analysis options
    analysis_type = st.selectbox(
        "Analyseart auswählen:",
        ["Gesamtübersicht", "Kategorische Analyse", "Numerische Analyse", "Faktor-Vergleiche"]
    )
    
    if analysis_type == "Gesamtübersicht":
        st.subheader("📈 Gesamtstatistiken")
        
        # Descriptive statistics
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Numerische Variablen:**")
            numeric_data = data[settings.NUMERIC_FEATURES + [settings.TARGET_COLUMN]]
            st.dataframe(numeric_data.describe(), use_container_width=True)
        
        with col2:
            st.write("**Kategorische Variablen:**")
            for cat_col in settings.CATEGORICAL_FEATURES[:5]:  # Show first 5
                if cat_col in data.columns:
                    st.write(f"**{cat_col}:**")
                    value_counts = data[cat_col].value_counts()
                    st.write(value_counts)
        
        # Multi-factor analysis
        st.subheader("🔄 Multi-Faktor Analyse")
        fig_multi = create_multiple_factor_analysis(data)
        st.plotly_chart(fig_multi, use_container_width=True)
    
    elif analysis_type == "Kategorische Analyse":
        st.subheader("📂 Kategorische Variablen Analyse")
        
        selected_category = st.selectbox(
            "Kategorie auswählen:",
            [col for col in settings.CATEGORICAL_FEATURES if col in data.columns]
        )
        
        if selected_category:
            # Performance by category
            fig_cat = create_categorical_performance_chart(data, selected_category)
            if fig_cat:
                st.plotly_chart(fig_cat, use_container_width=True)
            
            # Detailed statistics
            cat_analysis = db_queries.get_categorical_analysis(selected_category)
            if not cat_analysis.empty:
                st.subheader(f"📊 Detailstatistiken für {selected_category}")
                st.dataframe(cat_analysis, use_container_width=True)
    
    elif analysis_type == "Numerische Analyse":
        st.subheader("🔢 Numerische Variablen Analyse")
        
        # Scatter plot analysis
        col1, col2 = st.columns(2)
        with col1:
            x_var = st.selectbox("X-Achse:", settings.NUMERIC_FEATURES)
        with col2:
            y_var = st.selectbox("Y-Achse:", [settings.TARGET_COLUMN] + settings.NUMERIC_FEATURES)
        
        if x_var and y_var and x_var != y_var:
            fig_scatter = create_scatter_plot(data, x_var, y_var, 'Gender')
            st.plotly_chart(fig_scatter, use_container_width=True)
        
        # Study hours analysis
        st.subheader("📚 Lernstunden vs. Leistung")
        fig_study = create_study_hours_vs_score_scatter(data)
        st.plotly_chart(fig_study, use_container_width=True)
    
    elif analysis_type == "Faktor-Vergleiche":
        st.subheader("⚖️ Faktor-Vergleiche")
        
        # Demographics analysis
        fig_demo = create_performance_by_demographics(data)
        st.plotly_chart(fig_demo, use_container_width=True)
        
        # Study hours impact
        study_impact = db_queries.get_study_hours_impact()
        if not study_impact.empty:
            st.subheader("📊 Lernstunden-Einfluss")
            st.dataframe(study_impact, use_container_width=True)
    
    # Data export
    st.markdown("---")
    export_data_to_csv(data, "student_performance_analysis.csv")