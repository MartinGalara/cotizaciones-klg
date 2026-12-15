"""Carga de secretos locales no versionados (ej. ticket de api.mercadopublico.cl)."""
from __future__ import annotations

import os
from pathlib import Path

import yaml

DEFAULT_SECRETS_PATH = Path("catalogo/secrets.local.yaml")
ENV_VAR_MP_TICKET = "KLG_MP_TICKET"
PLACEHOLDER_PREFIX = "XXXX"


class SecretMissingError(RuntimeError):
    """El secreto pedido no esta configurado ni en archivo ni en env var."""


def _load_file(path: Path) -> dict:
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise SecretMissingError(f"{path} no contiene un mapping YAML valido")
    return data


def get_mercado_publico_ticket(
    secrets_path: Path = DEFAULT_SECRETS_PATH,
    env_var: str = ENV_VAR_MP_TICKET,
) -> str:
    """Devuelve el ticket de api.mercadopublico.cl.

    Orden de resolucion:
    1. Variable de entorno `KLG_MP_TICKET`.
    2. Clave `mercado_publico.ticket` en `catalogo/secrets.local.yaml`.

    Lanza `SecretMissingError` si no se encuentra o es placeholder.
    """
    env_value = os.environ.get(env_var, "").strip()
    if env_value and not env_value.startswith(PLACEHOLDER_PREFIX):
        return env_value

    data = _load_file(secrets_path)
    mp = data.get("mercado_publico") or {}
    ticket = (mp.get("ticket") or "").strip()

    if not ticket:
        raise SecretMissingError(
            f"Ticket de Mercado Publico no configurado. "
            f"Defini la env var {env_var} o copia "
            f"{secrets_path}.example a {secrets_path} y completa el ticket."
        )
    if ticket.startswith(PLACEHOLDER_PREFIX):
        raise SecretMissingError(
            f"Ticket de Mercado Publico es el placeholder '{ticket}'. "
            f"Reemplazalo con el valor real en {secrets_path}."
        )
    return ticket


def mask_ticket(ticket: str) -> str:
    """Enmascara el ticket para logging: '610F...6BE7'."""
    if not ticket or len(ticket) < 10:
        return "?"
    return f"{ticket[:4]}...{ticket[-4:]}"
