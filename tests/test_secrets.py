"""Tests de scripts.lib.secrets (carga de ticket Mercado Publico)."""
from __future__ import annotations

from pathlib import Path

import pytest

from scripts.lib.secrets import (
    SecretMissingError,
    get_mercado_publico_ticket,
    mask_ticket,
)


SAMPLE_TICKET = "11111111-2222-3333-4444-555555555555"
PLACEHOLDER = "XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX"


def _write_yaml(path: Path, ticket: str) -> None:
    path.write_text(
        f"mercado_publico:\n  ticket: \"{ticket}\"\n  rut_asociado: \"XX.XXX.XXX-X\"\n  owner: \"test\"\n",
        encoding="utf-8",
    )


def test_ticket_leido_desde_archivo(tmp_path, monkeypatch):
    monkeypatch.delenv("KLG_MP_TICKET", raising=False)
    secrets = tmp_path / "secrets.local.yaml"
    _write_yaml(secrets, SAMPLE_TICKET)

    ticket = get_mercado_publico_ticket(secrets_path=secrets)

    assert ticket == SAMPLE_TICKET


def test_env_var_tiene_prioridad(tmp_path, monkeypatch):
    monkeypatch.setenv("KLG_MP_TICKET", "ENV-VALUE-123")
    secrets = tmp_path / "secrets.local.yaml"
    _write_yaml(secrets, SAMPLE_TICKET)

    assert get_mercado_publico_ticket(secrets_path=secrets) == "ENV-VALUE-123"


def test_error_si_archivo_no_existe(tmp_path, monkeypatch):
    monkeypatch.delenv("KLG_MP_TICKET", raising=False)
    missing = tmp_path / "no-existe.yaml"

    with pytest.raises(SecretMissingError, match="no configurado"):
        get_mercado_publico_ticket(secrets_path=missing)


def test_error_si_ticket_es_placeholder(tmp_path, monkeypatch):
    monkeypatch.delenv("KLG_MP_TICKET", raising=False)
    secrets = tmp_path / "secrets.local.yaml"
    _write_yaml(secrets, PLACEHOLDER)

    with pytest.raises(SecretMissingError, match="placeholder"):
        get_mercado_publico_ticket(secrets_path=secrets)


def test_error_si_env_var_vacia_y_archivo_vacio(tmp_path, monkeypatch):
    monkeypatch.setenv("KLG_MP_TICKET", "   ")
    secrets = tmp_path / "secrets.local.yaml"
    secrets.write_text("mercado_publico:\n  ticket: \"\"\n", encoding="utf-8")

    with pytest.raises(SecretMissingError):
        get_mercado_publico_ticket(secrets_path=secrets)


def test_mask_ticket_oculta_medio():
    assert mask_ticket(SAMPLE_TICKET) == "1111...5555"


def test_mask_ticket_devuelve_interrogante_si_vacio():
    assert mask_ticket("") == "?"
    assert mask_ticket("abc") == "?"
