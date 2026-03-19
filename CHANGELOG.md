# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-03-19

### Added
- Initial release of Predicted vs Realized Fundamental Analysis Framework
- Quarterly financial data fetching from Yahoo Finance
- Rolling prediction interval computation using t-distribution
- Z-score analysis and classification (Within Band / Borderline / Outlier)
- Multi-company support for comparative analysis
- Adaptive rolling window with expanding initial phase
- Comprehensive visualization suite:
  - Prediction band charts with realized value overlay
  - Z-score heatmaps by company and metric
  - Status summary bar charts
  - Distribution analysis with Q-Q plots
- Statistical frameworks:
  - Shapiro-Wilk normality testing
  - Confidence interval estimation (90% default)
  - Outlier detection and classification
- Dark-themed matplotlib styling
- Professional reporting with accuracy metrics
- Support for custom company tickers
- Financial metrics tracked:
  - Revenue Growth %
  - Gross Margin %
  - Operating Margin %
  - Net Margin %
  - EPS Growth %
- Comprehensive documentation and README
- MIT License
- Contributing guidelines
- GitHub Actions CI/CD workflow

### Technical Details
- Framework uses expanding window initially, then caps at ROLLING_WINDOW size
- Minimum history requirement prevents premature predictions
- Extreme outlier clipping (±200%) for data quality
- Flexible ticker system supporting multiple exchanges
- Period configuration for data fetching (default 5 years)

### Known Limitations
- Requires stable internet connection for yfinance
- Quarterly data availability dependent on ticker and exchange
- T-distribution assumes normality in residuals
- No monthly/annual interval support (quarterly only)

## Future Planned Features

### Version 1.1.0
- [ ] Export results to CSV/Excel/JSON
- [ ] Interactive Plotly dashboard
- [ ] Caching mechanism for API calls
- [ ] Batch processing utilities

### Version 1.2.0
- [ ] Multi-currency support
- [ ] Monthly and annual prediction intervals
- [ ] Sector-level performance comparison
- [ ] Machine learning-based CI estimation

### Version 2.0.0
- [ ] REST API endpoint
- [ ] Web application interface
- [ ] Real-time alert system
- [ ] Historical backtest suite
- [ ] Advanced statistical models (GARCH, etc.)

---

## Version Template

### [X.Y.Z] - YYYY-MM-DD

#### Added
- New features

#### Changed
- Changes in existing functionality

#### Deprecated
- Soon-to-be removed features

#### Removed
- Removed features

#### Fixed
- Bug fixes

#### Security
- Security fixes or improvements
