from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("preflight", ROOT / "scripts/preflight.py")
assert SPEC and SPEC.loader
preflight = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(preflight)


def base_config() -> dict:
    return {
        "dry_run": True,
        "trading_mode": "futures",
        "margin_mode": "isolated",
        "stake_currency": "USDC",
        "stake_amount": 25,
        "max_open_trades": 2,
        "db_url": "sqlite:////freqtrade/user_data/state/tradesv3.paper.sqlite",
        "exchange": {
            "name": "hyperliquid",
            "walletAddress": "",
            "privateKey": "",
        },
        "order_types": {
            "emergency_exit": "market",
            "stoploss_on_exchange": True,
        },
    }


def test_merge_config_uses_nested_override() -> None:
    merged = preflight.merge_config(
        {"exchange": {"name": "hyperliquid", "privateKey": ""}, "dry_run": True},
        {"exchange": {"privateKey": "agent"}, "dry_run": False},
    )
    assert merged["exchange"] == {"name": "hyperliquid", "privateKey": "agent"}
    assert merged["dry_run"] is False


def test_paper_mode_accepts_blank_credentials() -> None:
    assert preflight.validate_config(base_config()) == []


def test_live_mode_requires_credentials_and_separate_database() -> None:
    config = base_config()
    config["dry_run"] = False
    errors = preflight.validate_config(config)
    assert "live mode requires exchange.walletAddress" in errors
    assert "live mode requires exchange.privateKey" in errors
    assert "live mode requires a separate live database" in errors


def test_live_mode_accepts_guarded_configuration() -> None:
    config = base_config()
    config.update(
        {
            "dry_run": False,
            "db_url": "sqlite:////freqtrade/user_data/state/tradesv3.live.sqlite",
        }
    )
    config["exchange"]["walletAddress"] = "0xaccount"
    config["exchange"]["privateKey"] = "0xagent"
    assert preflight.validate_config(config) == []


def test_live_mode_rejects_unsafe_limits_and_disabled_stops() -> None:
    config = base_config()
    config.update(
        {
            "dry_run": False,
            "db_url": "sqlite:////freqtrade/user_data/state/tradesv3.live.sqlite",
            "stake_amount": 26,
            "max_open_trades": 3,
        }
    )
    config["exchange"]["walletAddress"] = "0xaccount"
    config["exchange"]["privateKey"] = "0xagent"
    config["order_types"]["stoploss_on_exchange"] = False
    errors = preflight.validate_config(config)
    assert "live mode stake_amount must not exceed 25 USDC" in errors
    assert "live mode max_open_trades must not exceed 2" in errors
    assert "order_types.stoploss_on_exchange must be true" in errors
