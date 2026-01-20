from pathlib import Path


def test_project_structure():
    root = Path(__file__).resolve().parents[1]

    assert (root / "app").is_dir()
    assert (root / "templates").is_dir()
    assert (root / "static").is_dir()
    assert (root / "static" / "css").is_dir()
    assert (root / "static" / "js").is_dir()

    assert (root / "app" / "__init__.py").is_file()
    assert (root / "app" / "main.py").is_file()
    assert (root / "templates" / "base.html").is_file()
    assert (root / "templates" / "index.html").is_file()
    assert (root / "static" / "css" / "style.css").is_file()
    assert (root / "static" / "js" / "main.js").is_file()
    assert (root / "requirements.txt").is_file()
