"""Global configuration loaded from environment variables via Pydantic Settings."""

from __future__ import annotations

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class AegisSettings(BaseSettings):
    """Central configuration — all tunables live here, never hardcoded."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # ── Safety ──────────────────────────────────────────────────────────
    aegis_paper_mode: bool = Field(default=True, description="Must be True. Refuses to start otherwise.")

    # ── Alpaca (Paper Trading) ──────────────────────────────────────────
    alpaca_api_key: str = ""
    alpaca_secret_key: str = ""
    alpaca_base_url: str = "https://paper-api.alpaca.markets"

    # ── OANDA (Practice) ───────────────────────────────────────────────
    oanda_access_token: str = ""
    oanda_account_id: str = ""
    oanda_environment: str = "practice"

    # ── Binance (Testnet) ──────────────────────────────────────────────
    binance_api_key: str = ""
    binance_secret_key: str = ""
    binance_testnet: bool = True

    # ── Polymarket ─────────────────────────────────────────────────────
    polymarket_api_key: str = ""
    polymarket_private_key: str = ""

    # ── Kalshi ─────────────────────────────────────────────────────────
    kalshi_api_key: str = ""
    kalshi_private_key_path: str = ""

    # ── AI / Sentiment ─────────────────────────────────────────────────
    anthropic_api_key: str = ""
    claude_model: str = "claude-sonnet-4-20250514"
    claude_max_calls_per_hour: int = 30

    # ── Data Sources ───────────────────────────────────────────────────
    finnhub_api_key: str = ""

    # ── Infrastructure ─────────────────────────────────────────────────
    redis_url: str = "redis://localhost:6379"
    database_url: str = "sqlite+aiosqlite:///./aegis.sqlite"

    # ── Server ─────────────────────────────────────────────────────────
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    log_level: str = "INFO"

    # ── Retry / Resilience ─────────────────────────────────────────────
    default_max_retries: int = 3
    claude_max_retries: int = 2
    retry_backoff_base: float = 1.0

    # ── GDELT ──────────────────────────────────────────────────────────
    gdelt_poll_interval_seconds: int = 900  # 15 minutes

    # ── FinBERT ────────────────────────────────────────────────────────
    finbert_model_name: str = "ProsusAI/finbert"
    finbert_threshold: float = 0.7  # Forward to Claude above this magnitude

    def validate_paper_mode(self) -> None:
        """Hard safety check — refuse to start if paper mode is disabled."""
        if not self.aegis_paper_mode:
            raise RuntimeError(
                "AEGIS_PAPER_MODE is not True. AEGIS refuses to start in live mode. "
                "This is a paper-trading-only research project."
            )
        if "paper" not in self.alpaca_base_url:
            raise RuntimeError(
                "Alpaca base URL does not contain 'paper'. Refusing to start."
            )
        if self.oanda_environment != "practice":
            raise RuntimeError(
                "OANDA environment is not 'practice'. Refusing to start."
            )
        if not self.binance_testnet:
            raise RuntimeError(
                "Binance testnet mode is disabled. Refusing to start."
            )


def get_settings() -> AegisSettings:
    """Construct and validate settings from environment."""
    settings = AegisSettings()
    settings.validate_paper_mode()
    return settings
