"""Load and validate the YAML configuration."""

from dataclasses import dataclass
from pathlib import Path

import yaml


class ConfigError(ValueError):
    """A configuration file is missing or invalid."""


@dataclass(frozen=True)
class Company:
    slug: str
    name: str
    urls: list[str]


def _read_yaml(path: Path) -> dict:
    if not path.is_file():
        raise ConfigError(f"Config file not found: {path}")
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        raise ConfigError(f"Invalid YAML in {path}: {error}") from error
    if not isinstance(data, dict):
        raise ConfigError(f"Expected key-value pairs in {path}")
    return data


def load_settings(config_dir: Path) -> dict:
    return _read_yaml(config_dir / "settings.yaml")


def load_company(config_dir: Path, slug: str) -> Company:
    path = config_dir / "companies" / f"{slug}.yaml"
    data = _read_yaml(path)
    name, urls = data.get("name"), data.get("urls")
    if not isinstance(name, str) or not name:
        raise ConfigError(f"'name' must be non-empty text in {path}")
    if not isinstance(urls, list) or not urls or not all(isinstance(u, str) for u in urls):
        raise ConfigError(f"'urls' must be a non-empty list of URLs in {path}")
    return Company(slug=slug, name=name, urls=urls)
