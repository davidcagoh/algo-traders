#!/usr/bin/env python3
"""Validate the reusable Hyperliquid execution configuration before startup."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def merge_config(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = merge_config(merged[key], value)
        else:
            merged[key] = value
    return merged


def _validate_common(
    config: dict[str, Any],
    exchange: dict[str, Any],
    order_types: dict[str, Any],
) -> list[str]:
    errors: list[str] = []

    if not isinstance(config.get("dry_run"), bool):
        errors.append("dry_run must be explicitly true or false")
    if config.get("trading_mode") != "futures":
        errors.append("trading_mode must be futures")
    if config.get("margin_mode") != "isolated":
        errors.append("margin_mode must be isolated")
    if config.get("stake_currency") != "USDC":
        errors.append("stake_currency must be USDC")
    if exchange.get("name") != "hyperliquid":
        errors.append("exchange.name must be hyperliquid")
    if order_types.get("stoploss_on_exchange") is not True:
        errors.append("order_types.stoploss_on_exchange must be true")
    if order_types.get("emergency_exit") != "market":
        errors.append("order_types.emergency_exit must be market")
    return errors


def _validate_live(config: dict[str, Any], exchange: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if not exchange.get("walletAddress"):
        errors.append("live mode requires exchange.walletAddress")
    if not exchange.get("privateKey"):
        errors.append("live mode requires exchange.privateKey")
    db_url = str(config.get("db_url", ""))
    if "paper" in db_url or "dryrun" in db_url:
        errors.append("live mode requires a separate live database")
    if float(config.get("stake_amount", 0)) > 25:
        errors.append("live mode stake_amount must not exceed 25 USDC")
    if int(config.get("max_open_trades", 0)) > 2:
        errors.append("live mode max_open_trades must not exceed 2")
    return errors


def validate_config(config: dict[str, Any]) -> list[str]:
    exchange = config.get("exchange", {})
    order_types = config.get("order_types", {})
    errors = _validate_common(config, exchange, order_types)
    if config.get("dry_run") is False:
        errors.extend(_validate_live(config, exchange))
    return errors


def load_merged(base_path: Path, private_path: Path) -> dict[str, Any]:
    return merge_config(
        json.loads(base_path.read_text()),
        json.loads(private_path.read_text()),
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("private", type=Path)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    errors = validate_config(load_merged(args.base, args.private))
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    config = load_merged(args.base, args.private)
    mode = "live" if config["dry_run"] is False else "paper"
    print(f"Hyperliquid execution preflight passed ({mode} mode)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
