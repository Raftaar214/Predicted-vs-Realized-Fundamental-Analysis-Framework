"""
Utilities for the Predicted vs Realized Fundamental Analysis Framework
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, Tuple, Optional
import warnings

warnings.filterwarnings("ignore")


def load_config(config_path: str = "config.ini") -> Dict:
    """
    Load configuration from INI file.
    
    Args:
        config_path: Path to configuration file
        
    Returns:
        Dictionary with configuration settings
    """
    import configparser
    
    config = configparser.ConfigParser()
    config.read(config_path)
    
    return {
        'companies': dict(config['Companies']),
        'framework': dict(config['Framework']),
        'data': dict(config['Data']),
        'visualization': dict(config['Visualization']),
        'output': dict(config['Output']),
    }


def create_output_directory(output_dir: str = "./outputs"):
    """
    Create output directory if it doesn't exist.
    
    Args:
        output_dir: Path to output directory
    """
    Path(output_dir).mkdir(parents=True, exist_ok=True)


def export_results_to_csv(results: Dict, summary_df: pd.DataFrame, 
                          output_dir: str = "./outputs"):
    """
    Export framework results to CSV files.
    
    Args:
        results: Results dictionary from run_framework
        summary_df: Summary dataframe
        output_dir: Output directory path
    """
    create_output_directory(output_dir)
    
    # Export summary
    summary_df.to_csv(f"{output_dir}/summary.csv", index=False)
    
    # Export individual metrics
    for company, metrics in results.items():
        for metric, df in metrics.items():
            filename = f"{output_dir}/{company}_{metric.replace(' ', '_')}.csv"
            df.to_csv(filename)
    
    print(f"✅ Results exported to {output_dir}/")


def generate_report_text(summary_df: pd.DataFrame, window: int, 
                        ci_level: float) -> str:
    """
    Generate a text report of framework results.
    
    Args:
        summary_df: Summary dataframe
        window: Rolling window size
        ci_level: Confidence interval level
        
    Returns:
        Formatted report string
    """
    if summary_df.empty:
        return "No results to report."
    
    within = summary_df["Within_Band"].sum()
    total = len(summary_df)
    accuracy = within / total * 100
    avg_z = summary_df["Z_Score"].abs().mean()
    outliers = summary_df[summary_df["Status"] == "Outlier"]
    
    report = []
    report.append("=" * 68)
    report.append("  PREDICTED VS REALIZED FUNDAMENTAL ANALYSIS FRAMEWORK")
    report.append("  FINAL REPORT")
    report.append("=" * 68)
    report.append(f"  Rolling Window       : {window} Quarters")
    report.append(f"  Prediction Interval  : {int(ci_level*100)}%")
    report.append(f"  Companies            : {summary_df['Company'].nunique()}")
    report.append(f"  Metrics Tracked      : {summary_df['Metric'].nunique()}")
    report.append(f"  Total Observations   : {total}")
    report.append("-" * 68)
    report.append(f"  Within Band          : {within}/{total}  ({accuracy:.1f}%)")
    report.append(f"  Mean |Z-Score|       : {avg_z:.3f}σ")
    
    if accuracy >= 80:
        flag = "High ✓"
    elif accuracy >= 60:
        flag = "Moderate ⚠"
    else:
        flag = "Low ✗"
    
    report.append(f"  Framework Accuracy   : {flag}")
    report.append("-" * 68)
    
    if not outliers.empty:
        report.append("  ⚠ OUTLIERS:")
        for _, row in outliers.iterrows():
            d = "above" if row["Realized"] > row["Predicted_μ"] else "below"
            report.append(f"    • {row['Company']:10s} | "
                         f"{row['Metric']:22s} | "
                         f"z={row['Z_Score']:+.2f}σ  ({d} μ)")
    else:
        report.append("  ✅ All metrics within prediction band.")
    
    report.append("-" * 68)
    report.append("  KEY FORMULA:")
    report.append("  PI = μ ± t_(α/2,n-1) × σ × √(1 + 1/n)")
    report.append("  Z  = (Realized − μ) / σ")
    report.append("=" * 68)
    
    return "\n".join(report)


def validate_data(df: pd.DataFrame, min_points: int = 5) -> bool:
    """
    Validate if dataframe has sufficient non-null data.
    
    Args:
        df: Data to validate
        min_points: Minimum required non-null points
        
    Returns:
        True if data is valid, False otherwise
    """
    return len(df.dropna()) >= min_points


def clip_extreme_values(series: pd.Series, lower: float = -200, 
                       upper: float = 200) -> pd.Series:
    """
    Clip extreme outlier values.
    
    Args:
        series: Series to clip
        lower: Lower clipping bound
        upper: Upper clipping bound
        
    Returns:
        Clipped series
    """
    return series.clip(lower, upper)


def calculate_accuracy_metrics(summary_df: pd.DataFrame) -> Dict[str, float]:
    """
    Calculate framework accuracy metrics.
    
    Args:
        summary_df: Summary dataframe from framework
        
    Returns:
        Dictionary with accuracy metrics
    """
    if summary_df.empty:
        return {}
    
    metrics = {
        'within_band_percentage': (summary_df["Within_Band"].sum() / 
                                   len(summary_df) * 100),
        'mean_abs_zscore': summary_df["Z_Score"].abs().mean(),
        'outlier_count': len(summary_df[summary_df["Status"] == "Outlier"]),
        'borderline_count': len(summary_df[summary_df["Status"] == "Borderline"]),
        'total_observations': len(summary_df),
    }
    
    return metrics


def print_section_header(title: str, width: int = 68):
    """
    Print a formatted section header.
    
    Args:
        title: Header title
        width: Header width
    """
    print("\n" + "=" * width)
    print(f"  {title}")
    print("=" * width)
