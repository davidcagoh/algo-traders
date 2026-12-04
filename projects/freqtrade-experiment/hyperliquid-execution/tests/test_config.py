from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_base_config_is_paper_safe() -> None:
    config = json.loads((ROOT / "config.json").read_text())
    assert config["dry_run"] is True
    assert config["exchange"]["name"] == "hyperliquid"
    assert config["exchange"]["walletAddress"] == ""
    assert config["exchange"]["privateKey"] == ""
    assert config["exchange"]["pair_whitelist"] == ["BTC/USDC:USDC", "ETH/USDC:USDC"]
    assert config["trading_mode"] == "futures"
    assert config["margin_mode"] == "isolated"
    assert config["order_types"]["stoploss_on_exchange"] is True
    assert config["order_types"]["emergency_exit"] == "market"


def test_private_example_contains_no_credentials() -> None:
    config = json.loads((ROOT / "config.private.example.json").read_text())
    assert config["dry_run"] is True
    assert config["exchange"]["walletAddress"] == ""
    assert config["exchange"]["privateKey"] == ""


def test_private_and_runtime_assets_are_ignored() -> None:
    for path in ("config.private.json", "state/tradesv3.paper.sqlite", "logs/freqtrade.log"):
        result = subprocess.run(
            ["git", "check-ignore", "-q", path],
            cwd=ROOT,
            check=False,
        )
        assert result.returncode == 0, f"{path} must remain gitignored"

    example = subprocess.run(
        ["git", "check-ignore", "-q", "ops/.env.example"],
        cwd=ROOT,
        check=False,
    )
    assert example.returncode == 1, "tracked examples must not be gitignored"
