# Predicted vs Realized Fundamental Analysis Framework

A sophisticated Python framework for analyzing predicted vs realized fundamental metrics for listed companies. This framework uses statistical prediction intervals to compare expected market performance against realized quarterly results.

## Overview

The **Predicted vs Realized Fundamental Analysis Framework** is designed to:

- **Fetch quarterly financial metrics** from Yahoo Finance for multiple companies
- **Compute rolling prediction intervals** (PI) using t-distribution statistics
- **Compare realized values** against predicted bands to identify outliers
- **Visualize deviations** across companies and metrics
- **Assess framework accuracy** through statistical normality testing

### Key Features

✅ **Automated Data Fetching** - Retrieves up to 5 years of quarterly financial data  
✅ **Adaptive Rolling Windows** - Intelligent window management (expanding initially, then capped)  
✅ **Statistical Prediction Intervals** - Uses t-distribution for robust confidence bounds  
✅ **Z-Score Analysis** - Identifies outliers and borderline deviations  
✅ **Multi-Company Support** - Analyze multiple companies simultaneously  
✅ **Comprehensive Visualizations** - Band charts, heatmaps, distributions, and Q-Q plots  
✅ **Dark Theme** - Professional dark mode styled plots  

## Framework Architecture

The framework operates through 5 main components:

### 1. **Data Fetching** (`fetch_quarterly_metrics`)
Retrieves quarterly financials using yfinance:
- Revenue & Revenue Growth
- Gross Profit Margin
- Operating Profit Margin
- Net Income Margin
- EPS Growth

### 2. **Prediction Interval Engine** (`compute_prediction_interval`)
Computes rolling prediction bands:
$$\text{PI} = \mu \pm t_{\alpha/2,n-1} \cdot \sigma \cdot \sqrt{1 + \frac{1}{n}}$$

- **Expanding Window**: Uses all history initially
- **Adaptive Window**: Caps at specified rolling window size
- **Stability Check**: Filters extreme outliers (±200%)

### 3. **Framework Execution** (`run_framework`)
Orchestrates data fetching and PI computation across all metrics and companies.

### 4. **Statistical Analysis**
- **Z-Score Calculation**: $(Z = \frac{\text{Realized} - \mu}{\sigma})$
- **Classification**:
  - **Within Band**: $|Z| \leq 1.645$ (90% confidence)
  - **Borderline**: $1.645 < |Z| \leq 3$
  - **Outlier**: $|Z| > 3$

### 5. **Visualization & Reporting**
- Band charts with realized values overlay
- Z-score heatmaps by company
- Status summary bar charts
- Z-distribution with Q-Q plot (Shapiro-Wilk test)
- Final accuracy report

## Installation

### Requirements
- Python 3.8+
- pip or conda

### Setup

```bash
# Clone the repository
git clone https://github.com/Raftaar214/Predicted-vs-Realized-Fundamental-Analysis-Framework.git
cd Predicted-vs-Realized-Fundamental-Analysis-Framework

# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Running the Jupyter Notebook

```bash
jupyter notebook Predicted_vs_Realized_Fundamental_Analysis_Framework.ipynb
```

### Configuration Parameters

Edit the configuration cell to customize:

```python
COMPANIES = {
    "Reliance": "RELIANCE.NS",
    "TCS":      "TCS.NS",
    "Infosys":  "INFY.NS",
}

ROLLING_WINDOW = 4      # Rolling window size (quarters)
MIN_HISTORY    = 3      # Minimum historical quarters needed
CI_LEVEL       = 0.90   # Confidence interval (90%)
FETCH_PERIOD   = "5y"   # Data fetch period (5 years)
```

### Add Custom Companies

Replace ticker symbols in `COMPANIES` with Yahoo Finance tickers:
- India: `.NS` suffix (e.g., `RELIANCE.NS`)
- US: No suffix (e.g., `AAPL`)
- International: Use appropriate exchange suffix

## Output Files

The framework generates the following visualizations:

| File | Description |
|------|-------------|
| `band_<Company>_<Metric>.png` | Prediction band vs realized values |
| `zscore_heatmap.png` | Z-score heatmap (latest quarter) |
| `status_summary.png` | Metric status bar chart |
| `z_distribution.png` | Z-distribution + Q-Q plot |

## Metrics Analyzed

### Revenue Metrics
- **Revenue Growth %**: Quarter-over-quarter revenue change

### Profitability Metrics
- **Gross Margin %**: Gross profit / Revenue
- **Operating Margin %**: Operating income / Revenue
- **Net Margin %**: Net income / Revenue

### Efficiency Metrics
- **EPS Growth %**: Earnings per share growth

## Statistical Methodology

### Prediction Interval Calculation

The framework uses the **t-distribution** approach for robust prediction intervals:

$$\text{PI}_{90\%} = \mu \pm t_{0.05, n-1} \cdot \sigma \cdot \sqrt{1 + \frac{1}{n}}$$

Where:
- $\mu$ = Rolling mean (adaptive window)
- $\sigma$ = Rolling standard deviation
- $n$ = Sample size in rolling window
- $t_{0.05, n-1}$ = Critical value (two-tailed, 90% CI)

### Classification Logic

Realized values are classified based on z-scores:

$$Z = \frac{\text{Realized} - \mu}{\sigma}$$

- **Within Band**: $|Z| \leq 1.645$ → 90% of normal variation
- **Borderline**: $1.645 < |Z| \leq 3$ → Unexpected but possible
- **Outlier**: $|Z| > 3$ → Significant deviation

### Normality Testing

The **Shapiro-Wilk test** validates whether z-scores follow a normal distribution:
- **p > 0.05**: Cannot reject normality ✓ (framework assumption valid)
- **p ≤ 0.05**: Reject normality ✗ (consider non-parametric methods)

## Interpretation Guide

### Framework Accuracy

- **>80%**: ✓ High accuracy - Model is well-calibrated
- **60-80%**: ⚠ Moderate accuracy - Monitor for systematic biases
- **<60%**: ✗ Low accuracy - Consider adjusting window size or CI level

### Band Chart Analysis

- **Realized within band**: Expected behavior
- **Realized near edges**: Monitor for trend changes
- **Repeated outliers**: Possible systematic shift or data quality issue

### Heatmap Interpretation

- **Green (z ≈ 0)**: Values near expected range
- **Yellow (z ≈ ±1.5)**: Outside band but not extreme
- **Red (z ≈ ±3)**: Significant outliers requiring investigation

## Troubleshooting

### Issue: No financial data found
**Solution**: Verify ticker symbols, check internet connection, ensure yfinance is updated:
```bash
pip install --upgrade yfinance
```

### Issue: Insufficient quarters error
**Solution**: Increase `FETCH_PERIOD` to "10y" or adjust `MIN_HISTORY` downward

### Issue: Empty summary_df
**Solution**: Check data fetch output. Ensure financial metrics are available for selected companies.

## Project Structure

```
.
├── README.md                                          # Project documentation
├── requirements.txt                                   # Python dependencies
├── setup.py                                           # Package configuration
├── LICENSE                                            # MIT License
├── CONTRIBUTING.md                                    # Contribution guidelines
├── CHANGELOG.md                                       # Version history
├── .gitignore                                         # Git ignore rules
├── .github/workflows/test.yml                         # CI/CD workflow
└── Predicted_vs_Realized_Fundamental_Analysis_Framework.ipynb  # Main notebook
```

## Future Enhancements

- [ ] Export results to CSV/Excel
- [ ] Interactive web dashboard with Plotly
- [ ] Multi-currency support
- [ ] Monthly and annual prediction intervals
- [ ] Machine learning-based confidence interval estimation
- [ ] Sector-level performance comparison
- [ ] Automated anomaly detection alerts
- [ ] API endpoint for automated data fetching

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

## Author

**Project**: Predicted vs Realized Fundamental Analysis Framework  
**Maintainer**: [Raftaar214](https://github.com/Raftaar214)

## License

This project is licensed under the **MIT License** - see [LICENSE](LICENSE) file for details.

## Disclaimer

This framework is for educational and research purposes only. It does not constitute financial advice. Always consult a qualified financial advisor before making investment decisions.

## Citation

If you use this framework in your research, please cite:

```bibtex
@software{fidelfolio_framework,
  title = {Predicted vs Realized Fundamental Analysis Framework},
  author = {Raftaar214},
  year = {2024},
  url = {https://github.com/Raftaar214/Predicted-vs-Realized-Fundamental-Analysis-Framework}
}
```

## Support

For issues, questions, or suggestions:
- **GitHub Issues**: [Create an issue](https://github.com/Raftaar214/Predicted-vs-Realized-Fundamental-Analysis-Framework/issues)
- **Documentation**: See this README for detailed usage information

---

**Last Updated**: 2024  
**Status**: ✅ Active Development