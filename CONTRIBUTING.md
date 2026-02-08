# 🤝 Contributing to Telegram AI Agent

Thank you for considering contributing to this project! This document provides guidelines and instructions for contributing.

## 🌟 Ways to Contribute

- 🐛 **Report bugs**
- 💡 **Suggest features**
- 📝 **Improve documentation**
- 🔧 **Submit code changes**
- 🧪 **Write tests**
- 🌐 **Translate documentation**

## 📋 Getting Started

### 1. Fork and Clone

```bash
# Fork the repository on GitHub, then clone your fork
git clone https://github.com/YOUR_USERNAME/telegram-agent.git
cd telegram-agent
```

### 2. Set Up Development Environment

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install development dependencies (if any)
pip install -r requirements-dev.txt  # If this file exists
```

### 3. Create a Branch

```bash
# Create a branch for your changes
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

## 🐛 Reporting Bugs

### Before Reporting

1. **Check existing issues** to avoid duplicates
2. **Try the latest version** to see if it's already fixed
3. **Gather information** about your environment

### Bug Report Template

```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:

1. Send command '...'
2. See error

**Expected behavior**
What you expected to happen.

**Environment:**

- OS: [e.g., Windows 11, Ubuntu 22.04]
- Python version: [e.g., 3.11.0]
- Bot version: [e.g., commit hash or version number]

**Logs**
```

Paste relevant error messages or logs here

```

**Additional context**
Any other information about the problem.
```

## 💡 Suggesting Features

### Feature Request Template

```markdown
**Is your feature request related to a problem?**
A clear description of the problem. Ex. I'm frustrated when [...]

**Describe the solution you'd like**
A clear description of what you want to happen.

**Describe alternatives you've considered**
Other solutions or features you've considered.

**Additional context**
Screenshots, mockups, or examples from other projects.
```

## 🔧 Code Contributions

### Code Style

- **Follow PEP 8** for Python code
- **Use type hints** where appropriate
- **Write docstrings** for functions and classes
- **Keep functions focused** (single responsibility)
- **Use meaningful variable names**

Example:

```python
async def extract_recipient(message: str) -> Optional[str]:
    """
    Extract recipient name from a natural language message.

    Args:
        message: The user's input message

    Returns:
        Extracted recipient name or None if not found
    """
    # Implementation here
    pass
```

### Commit Messages

Follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

```
feat: add support for group messages
fix: resolve contact matching case sensitivity
docs: update setup guide with Windows instructions
refactor: simplify message parsing logic
test: add tests for fuzzy matching
```

### Pull Request Process

1. **Update documentation** if needed
2. **Add tests** for new features
3. **Ensure all tests pass**
4. **Update CHANGELOG.md** (if it exists)
5. **Create a pull request** with a clear description

### Pull Request Template

```markdown
**Description**
Brief description of what this PR does.

**Related Issue**
Fixes #123

**Type of Change**

- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

**Testing**
How has this been tested?

**Checklist**

- [ ] Code follows project style
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] All tests pass
```

## 🧪 Testing

### Running Tests

```bash
# If tests exist
python -m pytest

# With coverage
python -m pytest --cov=src
```

### Writing Tests

Place tests in `tests/` directory:

```python
import pytest
from src.services.contact import ContactService

def test_contact_resolution():
    service = ContactService()
    # Test implementation
    assert True
```

## 📝 Documentation

### Documentation Standards

- **Clear and concise** language
- **Code examples** for complex features
- **Screenshots** where helpful
- **Keep up-to-date** with code changes

### Building Documentation Locally

```bash
# If using Sphinx or similar
cd docs
make html
```

## 🎨 Design Philosophy

When contributing, keep these principles in mind:

1. **Privacy First**: Never collect user data unnecessarily
2. **Simplicity**: Keep the user experience simple
3. **Self-Hosted**: Maintain the self-hosted architecture
4. **Security**: Never compromise on security
5. **Documentation**: Every feature needs documentation

## 🚀 Release Process

(For maintainers)

1. Update version numbers
2. Update CHANGELOG.md
3. Create a git tag
4. Push to GitHub
5. Create a release on GitHub

## 📜 Code of Conduct

### Our Standards

- **Be respectful** and inclusive
- **Accept constructive criticism**
- **Focus on what's best** for the community
- **Show empathy** towards others

### Unacceptable Behavior

- Harassment or discriminatory language
- Trolling or insulting comments
- Publishing others' private information
- Other conduct inappropriate in a professional setting

## ❓ Questions?

- **Documentation**: Check [README.md](README.md) and [SETUP.md](SETUP.md)
- **Discussions**: Use GitHub Discussions for questions
- **Issues**: Use GitHub Issues for bugs/features only

## 📄 License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

## 🙏 Recognition

Contributors will be recognized in:

- README.md contributors section
- Release notes
- Special thanks in documentation

---

**Thank you for contributing!** 🎉

Every contribution, no matter how small, helps make this project better for everyone.
