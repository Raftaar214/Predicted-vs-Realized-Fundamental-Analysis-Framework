from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="predicted-vs-realized-fundamental-analysis",
    version="1.0.0",
    author="Raftaar214",
    description="A framework for analyzing predicted vs realized fundamental metrics using prediction intervals",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Raftaar214/Predicted-vs-Realized-Fundamental-Analysis-Framework",
    project_urls={
        "Bug Tracker": "https://github.com/Raftaar214/Predicted-vs-Realized-Fundamental-Analysis-Framework/issues",
        "Documentation": "https://github.com/Raftaar214/Predicted-vs-Realized-Fundamental-Analysis-Framework/blob/main/README.md",
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Financial and Insurance Industry",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering",
        "Topic :: Office/Business :: Financial",
    ],
    python_requires=">=3.8",
    install_requires=[
        "yfinance>=0.2.28",
        "scipy>=1.10.0",
        "matplotlib>=3.7.0",
        "seaborn>=0.12.0",
        "pandas>=1.5.0",
        "numpy>=1.24.0",
    ],
    extras_require={
        "dev": [
            "jupyter>=1.0.0",
            "nbconvert>=7.0.0",
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
        ],
    },
    keywords=[
        "financial-analysis",
        "prediction-intervals",
        "fundamental-analysis",
        "statistics",
        "data-science",
        "finance",
        "stock-analysis",
    ],
)
