# utils/helpers.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.figure_factory as ff
from plotly.subplots import make_subplots
import numpy as np
from typing import Dict, Any, List
import time
from config.settings import settings

def display_kpi_metrics(stats: Dict[str, Any]):
    """Display key performance indicators in cards"""
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="📊 Gesamtstudenten", 
            value=f"{stats.get('total_students', 0):,}"
        )
    
    with col2:
        st.metric(
            label="🎯 Ø Prüfungspunktzahl", 
            value=f"{stats.get('avg_exam_score', 0):.1f}",
            delta=f"±{stats.get('std_exam_score', 0):.1f}"
        )
    
    with col3:
        st.metric(
            label="📚 Ø Lernstunden", 
            value=f"{stats.get('avg_hours_studied', 0):.1f}h"
        )
    
    with col4:
        st.metric(
            label="🎓 Ø Anwesenheit", 
            value=f"{stats.get('avg_attendance', 0):.1f}%"
        )

def create_exam_score_distribution(df: pd.DataFrame):
    """Create exam score distribution chart"""
    fig = px.histogram(
        df, 
        x='Exam_Score', 
        nbins=25,
        title='Verteilung der Prüfungsergebnisse',
        labels={'Exam_Score': 'Prüfungspunktzahl', 'count': 'Anzahl Studenten'},
        color_discrete_sequence=['#3498db']
    )
    
    # Add mean line
    mean_score = df['Exam_Score'].mean()
    fig.add_vline(
        x=mean_score, 
        line_dash="dash", 
        line_color="red",
        annotation_text=f"Durchschnitt: {mean_score:.1f}"
    )
    
    fig.update_layout(
        xaxis_title="Prüfungspunktzahl",
        yaxis_title="Anzahl Studenten",
        showlegend=False
    )
    return fig

def create_correlation_heatmap(df: pd.DataFrame):
    """Create correlation heatmap for numeric features"""
    numeric_cols = [col for col in settings.NUMERIC_FEATURES + [settings.TARGET_COLUMN] 
                   if col in df.columns]
    
    correlation_matrix = df[numeric_cols].corr()
    
    fig = px.imshow(
        correlation_matrix,
        text_auto=True,
        aspect="auto",
        title="Korrelationsmatrix der numerischen Variablen",
        color_continuous_scale="RdBu_r",
        zmin=-1, zmax=1
    )
    
    fig.update_layout(
        width=800,
        height=600
    )
    return fig

def create_categorical_performance_chart(df: pd.DataFrame, category: str):
    """Create performance chart for categorical variable"""
    if category not in df.columns:
        return None
    
    # Group by category and calculate stats
    stats = df.groupby(category)['Exam_Score'].agg(['mean', 'count', 'std']).reset_index()
    stats = stats.sort_values('mean', ascending=True)
    
    fig = px.bar(
        stats, 
        x='mean', 
        y=category,
        orientation='h',
        title=f'Durchschnittliche Prüfungspunktzahl nach {category}',
        labels={'mean': 'Durchschnittliche Punktzahl', category: category},
        text='mean'
    )
    
    fig.update_traces(texttemplate='%{text:.1f}', textposition='outside')
    return fig

def create_study_hours_vs_score_scatter(df: pd.DataFrame):
    """Create scatter plot of study hours vs exam score"""
    fig = px.scatter(
        df, 
        x='Hours_Studied', 
        y='Exam_Score',
        color='Gender',
        size='Attendance',
        hover_data=['Previous_Scores', 'Sleep_Hours'],
        title='Lernstunden vs. Prüfungsergebnis',
        labels={
            'Hours_Studied': 'Lernstunden pro Woche',
            'Exam_Score': 'Prüfungspunktzahl'
        }
    )
    
    # Add trendline
    fig.add_traces(
        px.scatter(df, x='Hours_Studied', y='Exam_Score', trendline="ols").data[1:]
    )
    
    return fig

def create_multiple_factor_analysis(df: pd.DataFrame):
    """Create subplot analysis of multiple factors"""
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=[
            'Tutoring Sessions Impact',
            'Sleep Hours vs Performance', 
            'Family Income Impact',
            'School Type Comparison'
        ],
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"secondary_y": False}]]
    )
    
    # Tutoring impact
    tutoring_stats = df.groupby('Tutoring_Sessions')['Exam_Score'].mean().reset_index()
    fig.add_trace(
        go.Scatter(x=tutoring_stats['Tutoring_Sessions'], 
                  y=tutoring_stats['Exam_Score'],
                  mode='lines+markers',
                  name='Tutoring Impact'),
        row=1, col=1
    )
    
    # Sleep hours impact
    sleep_stats = df.groupby('Sleep_Hours')['Exam_Score'].mean().reset_index()
    fig.add_trace(
        go.Scatter(x=sleep_stats['Sleep_Hours'], 
                  y=sleep_stats['Exam_Score'],
                  mode='lines+markers',
                  name='Sleep Impact'),
        row=1, col=2
    )
    
    # Family income
    income_stats = df.groupby('Family_Income')['Exam_Score'].mean().reset_index()
    fig.add_trace(
        go.Bar(x=income_stats['Family_Income'], 
               y=income_stats['Exam_Score'],
               name='Income Impact'),
        row=2, col=1
    )
    
    # School type
    school_stats = df.groupby('School_Type')['Exam_Score'].mean().reset_index()
    fig.add_trace(
        go.Bar(x=school_stats['School_Type'], 
               y=school_stats['Exam_Score'],
               name='School Impact'),
        row=2, col=2
    )
    
    fig.update_layout(height=800, showlegend=False, title_text="Multi-Faktor Analyse")
    return fig

def create_performance_by_demographics(df: pd.DataFrame):
    """Create demographic analysis charts"""
    
    # Gender and school type analysis
    pivot_data = df.pivot_table(
        values='Exam_Score', 
        index='Gender', 
        columns='School_Type', 
        aggfunc='mean'
    )
    
    fig = px.imshow(
        pivot_data,
        text_auto=True,
        title="Durchschnittliche Leistung: Geschlecht vs. Schultyp",
        labels={'x': 'Schultyp', 'y': 'Geschlecht', 'color': 'Ø Punktzahl'}
    )
    
    return fig

def create_feature_importance_chart(importance_df: pd.DataFrame):
    """Create feature importance chart"""
    if importance_df is None or importance_df.empty:
        return None
    
    # Take top 15 features
    top_features = importance_df.head(15)
    
    fig = px.bar(
        top_features,
        x='importance',
        y='feature',
        orientation='h',
        title='Feature Importance - Top 15 Faktoren',
        labels={'importance': 'Wichtigkeit', 'feature': 'Merkmal'}
    )
    
    fig.update_layout(yaxis={'categoryorder': 'total ascending'})
    return fig

def create_prediction_gauge(predicted_score: float):
    """Create gauge chart for prediction"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = predicted_score,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Vorhergesagte Prüfungspunktzahl"},
        delta = {'reference': 75},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 50], 'color': "lightgray"},
                {'range': [50, 75], 'color': "gray"},
                {'range': [75, 100], 'color': "green"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    
    fig.update_layout(height=400)
    return fig

def display_model_metrics(metrics: Dict[str, Any]):
    """Display model performance metrics"""
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="R² Score (Test)",
            value=f"{metrics.get('test_r2', 0):.3f}",
            help="Bestimmtheitsmaß - wie gut das Modell die Varianz erklärt"
        )
    
    with col2:
        st.metric(
            label="RMSE",
            value=f"{metrics.get('test_rmse', 0):.2f}",
            help="Root Mean Square Error - durchschnittlicher Vorhersagefehler"
        )
    
    with col3:
        st.metric(
            label="MAE", 
            value=f"{metrics.get('test_mae', 0):.2f}",
            help="Mean Absolute Error - durchschnittliche absolute Abweichung"
        )
    
    with col4:
        st.metric(
            label="CV Score",
            value=f"{metrics.get('cv_mean', 0):.3f} ±{metrics.get('cv_std', 0):.3f}",
            help="Cross-Validation Score mit Standardabweichung"
        )

def format_dataframe_for_display(df: pd.DataFrame) -> pd.DataFrame:
    """Format DataFrame for better display"""
    df_display = df.copy()
    
    # Round numeric columns
    numeric_cols = df_display.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        df_display[col] = df_display[col].round(2)
    
    return df_display

def validate_prediction_inputs(**kwargs) -> List[str]:
    """Validate inputs for prediction"""
    errors = []
    
    # Validate numeric ranges
    validations = {
        'Hours_Studied': (0, 50, "Lernstunden müssen zwischen 0 und 50 liegen"),
        'Attendance': (0, 100, "Anwesenheit muss zwischen 0 und 100% liegen"),
        'Sleep_Hours': (4, 12, "Schlafstunden müssen zwischen 4 und 12 liegen"),
        'Previous_Scores': (0, 100, "Vorherige Punkte müssen zwischen 0 und 100 liegen"),
        'Tutoring_Sessions': (0, 20, "Nachhilfestunden müssen zwischen 0 und 20 liegen"),
        'Physical_Activity': (0, 20, "Sportliche Aktivität muss zwischen 0 und 20 Stunden liegen")
    }
    
    for field, (min_val, max_val, message) in validations.items():
        if field in kwargs:
            value = kwargs[field]
            if not (min_val <= value <= max_val):
                errors.append(message)
    
    return errors

def auto_refresh_indicator(refresh_interval: int = 30):
    """Show auto refresh countdown"""
    if 'last_refresh' not in st.session_state:
        st.session_state.last_refresh = time.time()
    
    current_time = time.time()
    time_since_refresh = current_time - st.session_state.last_refresh
    
    if time_since_refresh >= refresh_interval:
        st.session_state.last_refresh = current_time
        st.rerun()
    
    remaining_time = refresh_interval - int(time_since_refresh)
    if remaining_time > 0:
        st.sidebar.info(f"🔄 Nächste Aktualisierung in {remaining_time}s")

def export_data_to_csv(df: pd.DataFrame, filename: str = "student_performance_data.csv"):
    """Create CSV download button"""
    csv = df.to_csv(index=False)
    st.download_button(
        label="📥 Daten als CSV herunterladen",
        data=csv,
        file_name=filename,
        mime="text/csv"
    )
