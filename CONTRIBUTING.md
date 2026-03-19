# Contributing to Predicted vs Realized Fundamental Analysis Framework

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/Predicted-vs-Realized-Fundamental-Analysis-Framework.git
   cd Predicted-vs-Realized-Fundamental-Analysis-Framework
   ```
3. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. **Install development dependencies**:
   ```bash
   pip install -r requirements.txt
   pip install jupyter nbconvert
   ```

## Making Changes

### Code Style
- Follow PEP 8 conventions
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions focused and modular

### Jupyter Notebook Changes
- Clear outputs before committing
- Add markdown cells explaining each section
- Include docstrings in functions
- Test thoroughly before pushing

### Commit Messages
- Use clear, descriptive messages
- Start with a verb (Add, Fix, Update, etc.)
- Reference issues when applicable (e.g., "Fixes #123")

Examples:
```
Add support for monthly prediction intervals
Fix data fetching timeout issue
Update documentation for API changes
```

## Submitting Changes

1. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** and test thoroughly

3. **Commit your changes**:
   ```bash
   git add .
   git commit -m "Descriptive commit message"
   ```

4. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Open a Pull Request** on GitHub with:
   - Clear title describing the change
   - Description of what changed and why
   - Reference to related issues
   - Screenshots if applicable

## Types of Contributions

### Bug Reports
- **Title**: Brief description of the bug
- **Description**: Detailed explanation
- **Steps to Reproduce**: Clear steps to reproduce
- **Expected Behavior**: What should happen
- **Actual Behavior**: What actually happens
- **Environment**: Python version, OS, etc.

### Feature Requests
- **Title**: Brief description of the feature
- **Description**: Detailed explanation of the feature
- **Use Case**: Why this feature is needed
- **Proposed Solution**: How you envision it working

### Documentation
- Improve README clarity
- Add examples
- Fix typos
- Expand sections

## Testing

Before submitting:
- Test with different Python versions
- Verify with sample data
- Check for error cases
- Run any existing tests

## Review Process

- Maintainers will review your PR
- Address feedback and requested changes
- Tests must pass
- Code will be merged once approved

## Code of Conduct

By participating, you agree to maintain a respectful and inclusive community:
- Be respectful of different opinions
- Provide constructive feedback
- Help others learn
- Report issues professionally

## Questions?

- **Open an issue** for questions or clarifications
- **Check existing issues** before posting
- **Use discussions** for general questions

## License

By contributing, you agree that your contributions will be licensed under the same MIT License as the project.

---

Thank you for contributing! 🙌
