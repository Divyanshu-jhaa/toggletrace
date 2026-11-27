import importlib.metadata

import toggletrace


def test_version_is_string() -> None:
    assert isinstance(toggletrace.__version__, str)
    assert toggletrace.__version__


def test_version_matches_metadata() -> None:
    assert importlib.metadata.version("toggletrace") == toggletrace.__version__


def test_pyproject_version_matches_package() -> None:
    # Ensure pyproject.toml version equals __version__ (single source check)
    import pathlib
    import re

    pyproject = pathlib.Path(__file__).parents[1] / "pyproject.toml"
    text = pyproject.read_text(encoding="utf-8")
    m = re.search(r'^version\s*=\s*"([^"]+)"', text, re.MULTILINE)
    assert m is not None, "version not found in pyproject.toml"
    assert m.group(1) == toggletrace.__version__
