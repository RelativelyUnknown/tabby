# Docstrings and API reference

Formats from PEP 257, numpydoc and the Google Python Style Guide. What to say and never say: `../tabby/development/code/minimalism-reuse-names.md`.

## Choosing a format

Google style is the default. The project's own setting wins, found in this order:

1. **`pyproject.toml`.** `[tool.ruff.lint.pydocstyle] convention` (or `[tool.pydocstyle] convention`) says `google`, `numpy` or `pep257`. `numpy` means numpydoc; `pep257` means a plain summary with prose. `tabby/scripts/detect.py` prints it as `docstring style:`.
2. **Other config.** `napoleon_google_docstring` or `numpydoc` in `docs/conf.py`, `docstring_style` under `mkdocstrings` in `mkdocs.yml`.
3. **Existing docstrings.** Read five; use their format, even if you prefer another. Sphinx field lists (`:param x:`, `:returns:`) stay reST fields.
4. **Nothing set: Google style.** For a new project, also add `convention = "google"` under `[tool.ruff.lint.pydocstyle]` so the choice is written down.

A scientific or numerical library (NumPy, pandas, SciPy style) is numpydoc only when steps 1 to 3 say so. Never mix formats in one package. Type hints carry types; repeat a type in the docstring only where the convention requires it (numpydoc's validator expects `x : int`).

## PEP 257 basics

- Triple double quotes. One line: `"""Return the user's display name."""`. Multi-line: summary line, blank line, details, closing quotes on their own line.
- Skip the docstring when the name and signature already say it. Otherwise one imperative line; add sections only for what the signature cannot say (raises, side effects, a surprise). Never repeat the type hints in prose.
- Summary: one sentence on one line, ends with a period, does not restate the signature.
- PEP 257 and numpydoc use the imperative ("Return", "Compute"); Google style permits "Returns ...". Keep the project's.
- Class docstring: what an instance represents; constructor parameters there or in `__init__`, not both. Module docstring: one line of purpose. Private helpers get one only when not obvious.

## numpydoc

Section order: summary, extended summary, Parameters, Returns/Yields, Raises, Warns, See Also, Notes, References, Examples. Only sections with content.

```python
def resample(series, rule, *, closed="left"):
    """Resample a time series to a new frequency.

    Parameters
    ----------
    series : pandas.Series
        Values indexed by a monotonic ``DatetimeIndex``.
    rule : str
        Target frequency as an offset alias, for example ``"15min"``.
    closed : {"left", "right"}, default "left"
        Which side of each bin interval is closed.

    Returns
    -------
    pandas.Series
        The resampled series, one value per bin.

    Raises
    ------
    ValueError
        If the index is not monotonic.

    Examples
    --------
    >>> resample(prices, "1h").head(2)
    2026-01-01 00:00:00    10.5
    2026-01-01 01:00:00    11.0
    Freq: h, dtype: float64
    """
```

- Headers underlined with dashes of equal length. Parameter lines: `name : type`; optional ones say `default X` or `optional`. Closed sets: `{"a", "b"}`.
- Validate structure with the `numpydoc-validation` pre-commit hook or `numpydoc_validation_checks` in Sphinx.

## Google style

```python
def fetch_rows(table: str, *, limit: int = 100) -> list[Row]:
    """Fetch rows from a table, newest first.

    Args:
        table: Fully qualified table name.
        limit: Maximum number of rows to return.

    Returns:
        The rows, at most ``limit``. Empty if the table is empty.

    Raises:
        TableNotFoundError: If the table does not exist.
    """
```

Sections: `Args:`, `Returns:`/`Yields:`, `Raises:`, `Attributes:` (classes), `Examples:`, `Note:`. No types when annotated.

## Rendering with Sphinx or MkDocs

- Sphinx: `sphinx.ext.autodoc` plus `napoleon` (numpydoc or Google style) or the `numpydoc` extension. MkDocs: `mkdocstrings[python]` with `docstring_style` set to the project's format.
- Cross-reference objects (`:func:`pkg.load`` in reST, `[pkg.load][]` in mkdocstrings), not plain text.
- Build with warnings as errors (`sphinx-build -W`, `mkdocs build --strict`) so broken references fail CI.

## Examples in docstrings

- Doctest format (`>>>`), short, deterministic output. Run them: `pytest --doctest-modules` or `python -m doctest`.
- Avoid varying output (addresses, timestamps); show a stable form or use `# doctest: +ELLIPSIS` on purpose. One example of the common call beats five covering every parameter.

## Lint configuration

```toml
[tool.ruff.lint]
extend-select = ["D2", "D3", "D4"]   # docstring format rules; D1xx (missing docstrings) left off

[tool.ruff.lint.pydocstyle]
convention = "google"   # or "numpy", "pep257"
```

`convention` turns off rules that conflict with that format (D401, imperative summary, is off under `google`). Do not select `D1xx` missing-docstring rules: they push filler onto self-explaining code ([build-and-lint-tooling.md](../tabby/development/library/shared/build-and-lint-tooling.md)). Add docstrings where the reader needs them.
