# Quick Start Guide

## 5-Minute Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Notebook
```bash
jupyter notebook Predicted_vs_Realized_Fundamental_Analysis_Framework.ipynb
```

### 3. Watch the Output
- Framework fetches data automatically
- Generates summary table
- Creates 4 visualization files

## Customization

### Change Companies
Edit Cell 2 (Configuration):
```python
COMPANIES = {
    "Your Company": "TICKER.NS",  # Add yours here
}
```

### Adjust Confidence Level
```python
CI_LEVEL = 0.95  # 95% instead of 90%
```

### Use Different Time Period
```python
FETCH_PERIOD = "10y"  # 10 years instead of 5
```

## Understanding Results

### Summary Table
- **Within_Band**: ✓ Expected (90% of cases)
- **Borderline**: Unusual but possible
- **Outlier**: Significant deviation

### Band Chart
- **Blue line**: Rolling average (μ)
- **Orange line**: Actual value (Realized)
- **Green shaded area**: Prediction band

### Z-Score Heatmap
- **Green**: Normal behavior (|Z| < 1.645)
- **Yellow**: Unusual (1.645 < |Z| < 3)
- **Red**: Extreme (|Z| > 3)

## Troubleshooting

| Problem | Solution |
|---------|----------|
| No data found | Check internet, update yfinance: `pip install --upgrade yfinance` |
| Empty results | Increase `FETCH_PERIOD` to "10y" |
| Slow execution | Reduce number of companies in `COMPANIES` dict |

## Next Steps

1. **Explore Results**: Analyze generated PNG files
2. **Custom Analysis**: Modify cells for your metrics
3. **Export Data**: Use utilities in `utils.py`
4. **Share Findings**: Save/publish notebook results

## Documentation

- **Full Details**: See [README.md](README.md)
- **Contribute**: See [CONTRIBUTING.md](CONTRIBUTING.md)
- **Changes**: See [CHANGELOG.md](CHANGELOG.md)

---

**Happy Analyzing! 📊**
