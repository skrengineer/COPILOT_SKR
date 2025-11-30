# AI Coding Agent Instructions

## Project Overview

This is a Python string utilities library (`string_utils.py`) with a single `StringUtils` class providing static methods for common string manipulations. The project uses pytest for testing with a comprehensive test suite.

## Code Style & Conventions

### Python Patterns

- **All methods are `@staticmethod`** - No instance state, class used as namespace
- **Comprehensive docstrings required** - Google-style format with Args, Returns sections
- **Type hints mandatory** - All function signatures include parameter and return types
- **Defensive programming** - Methods handle empty strings, edge cases gracefully

Example from codebase:

```python
@staticmethod
def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to a maximum length with optional suffix.

    Args:
        text: The string to truncate
        max_length: Maximum length of the result
        suffix: Suffix to append if truncated (default: "...")

    Returns:
        Truncated string
    """
```

### Naming Conventions

- **Constants**: `UPPER_SNAKE_CASE` (e.g., `TOTAL_ENROLLMENT`, `PI`)
- **Functions/methods**: `snake_case` (e.g., `calculate_circle_area`, `snake_to_camel`)
- **Classes**: `PascalCase` (e.g., `StringUtils`)
- **Boolean parameters**: Descriptive names like `case_sensitive`, `preserve_order`

## Testing Strategy

### Test Structure

- Tests located in `tests/` directory with `test_*.py` naming
- Two test classes per module: `Test<ClassName>` for standard tests, `Test<ClassName>EdgeCases` for edge cases
- Pytest configuration in `pytest.ini` with verbose output (`-v`) and short tracebacks

### Test Pattern (from `test_string_utils.py`)

```python
class TestStringUtils:
    """Test suite for StringUtils class."""

    def test_method_name(self):
        """Test description in docstring."""
        assert StringUtils.method("input") == "expected"
        assert StringUtils.method("") == ""  # Always test empty strings
        assert StringUtils.method("edge") == "case"
```

### Edge Case Coverage Required

- Empty strings (`""`)
- Single characters (`"a"`)
- Special characters (`"!@#$"`)
- Whitespace variations (`"  spaces  "`)
- Boolean parameter variations (when applicable)

Run tests: `pytest` (uses `pytest.ini` config automatically)

## Development Workflow

### Running the Project

- Demo script: `python main.py` - Shows all utility functions in action
- Entry point demonstrates each method with example outputs

### Virtual Environment

- Project uses `venv/` for dependencies (already in workspace)
- Activate before development to ensure correct Python environment

## Function Design Principles

1. **Input validation** - Check bounds before processing (e.g., `absentees` range checks, negative radius)
2. **Flexible parameters** - Provide sensible defaults for optional args
3. **Error handling** - Raise descriptive errors: `throw new Error("Radius cannot be negative")`
4. **Pure functions** - No side effects, same input → same output
5. **Single responsibility** - Each method does one thing well

## When Adding New Utilities

1. Add method to `StringUtils` class as `@staticmethod`
2. Include complete docstring with Args/Returns
3. Create corresponding test class in `tests/test_string_utils.py`
4. Test standard cases + edge cases (empty, single char, special chars)
5. Update `main.py` demo if significant feature
6. Update README.md feature list

## Cross-Language Development Notes

When implementing similar utilities in TypeScript:

- Use exported functions or exported constants (see `calculateCircleArea`, `calculatePresenceCount`)
- Maintain same naming conventions (camelCase for TS functions)
- Include input validation with descriptive error messages
- Use number type for numeric parameters, string for text
