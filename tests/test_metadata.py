import tomllib
from pathlib import Path


def test_package_metadata_is_complete():
    data = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))
    package = data["tool"]["poetry"]
    assert package["name"] == "theosintvault"
    assert package["version"]
    assert package["license"] == "MIT"
