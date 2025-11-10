"""
Visualization Module
Creates charts and graphs for data insights
"""
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from typing import Optional, Dict, List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Visualizations:
    """Handles creation of data visualizations"""
    
    @staticmethod
    def create_bar_chart(df: pd.DataFrame, x: str, y: str, title: str, 
                        color_col: Optional[str] = None) -> go.Figure:
        """Create a bar chart"""
        if color_col:
            fig = px.bar(df, x=x, y=y, color=color_col, title=title,
                        labels={x: x.replace('_', ' ').title(), 
                               y: y.replace('_', ' ').title()})
        else:
            fig = px.bar(df, x=x, y=y, title=title,
                        labels={x: x.replace('_', ' ').title(), 
                               y: y.replace('_', ' ').title()})
        
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12),
            height=400
        )
        return fig
    
    @staticmethod
    def create_line_chart(df: pd.DataFrame, x: str, y: str, title: str,
                          color_col: Optional[str] = None) -> go.Figure:
        """Create a line chart"""
        if color_col:
            fig = px.line(df, x=x, y=y, color=color_col, title=title,
                         labels={x: x.replace('_', ' ').title(), 
                                y: y.replace('_', ' ').title()})
        else:
            fig = px.line(df, x=x, y=y, title=title,
                         labels={x: x.replace('_', ' ').title(), 
                                y: y.replace('_', ' ').title()})
        
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12),
            height=400
        )
        return fig
    
    @staticmethod
    def create_pie_chart(df: pd.DataFrame, names: str, values: str, title: str) -> go.Figure:
        """Create a pie chart"""
        fig = px.pie(df, names=names, values=values, title=title)
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12),
            height=400
        )
        return fig
    
    @staticmethod
    def create_scatter_plot(df: pd.DataFrame, x: str, y: str, title: str,
                           color_col: Optional[str] = None, size_col: Optional[str] = None) -> go.Figure:
        """Create a scatter plot"""
        fig = px.scatter(df, x=x, y=y, color=color_col, size=size_col, title=title,
                        labels={x: x.replace('_', ' ').title(), 
                               y: y.replace('_', ' ').title()})
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12),
            height=400
        )
        return fig
    
    @staticmethod
    def auto_visualize(df: pd.DataFrame, title: str = "Data Visualization") -> Optional[go.Figure]:
        """Automatically choose visualization type based on data"""
        if df is None or df.empty:
            return None
        
        # If only 2 columns, create a simple bar or line chart
        if len(df.columns) == 2:
            x_col, y_col = df.columns[0], df.columns[1]
            
            # Check if x is numeric or categorical
            if pd.api.types.is_numeric_dtype(df[x_col]):
                return Visualizations.create_scatter_plot(df, x_col, y_col, title)
            else:
                # If y is numeric, use bar chart
                if pd.api.types.is_numeric_dtype(df[y_col]):
                    return Visualizations.create_bar_chart(df, x_col, y_col, title)
        
        # If more columns, try to find numeric and categorical columns
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        categorical_cols = df.select_dtypes(exclude=['number']).columns.tolist()
        
        if len(numeric_cols) >= 1 and len(categorical_cols) >= 1:
            x_col = categorical_cols[0]
            y_col = numeric_cols[0]
            return Visualizations.create_bar_chart(df, x_col, y_col, title)
        
        return None
    
    @staticmethod
    def create_time_series(df: pd.DataFrame, date_col: str, value_col: str, 
                          title: str, group_col: Optional[str] = None) -> go.Figure:
        """Create a time series chart"""
        df[date_col] = pd.to_datetime(df[date_col])
        df = df.sort_values(date_col)
        
        if group_col:
            fig = px.line(df, x=date_col, y=value_col, color=group_col, title=title)
        else:
            fig = px.line(df, x=date_col, y=value_col, title=title)
        
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12),
            height=400,
            xaxis_title=date_col.replace('_', ' ').title(),
            yaxis_title=value_col.replace('_', ' ').title()
        )
        return fig

