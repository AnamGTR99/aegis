"""Full asset universe definition — every instrument AEGIS tracks.

Reference: core_architecture.md Section 3.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class AssetClass(StrEnum):
    EQUITY = "equity"
    ETF = "etf"
    COMMODITY_ETF = "commodity_etf"
    CRYPTO = "crypto"
    FOREX = "forex"
    OPTION = "option"
    PREDICTION = "prediction"


class Broker(StrEnum):
    ALPACA = "alpaca"
    OANDA = "oanda"
    BINANCE = "binance"
    POLYMARKET = "polymarket"
    KALSHI = "kalshi"


@dataclass(frozen=True)
class Asset:
    symbol: str
    name: str
    asset_class: AssetClass
    broker: Broker
    sector: str


# ── Equities & ETFs (Alpaca) ──────────────────────────────────────────────

DEFENSE_STOCKS = [
    Asset("LMT", "Lockheed Martin", AssetClass.EQUITY, Broker.ALPACA, "defense"),
    Asset("RTX", "RTX Corp", AssetClass.EQUITY, Broker.ALPACA, "defense"),
    Asset("NOC", "Northrop Grumman", AssetClass.EQUITY, Broker.ALPACA, "defense"),
    Asset("GD", "General Dynamics", AssetClass.EQUITY, Broker.ALPACA, "defense"),
    Asset("LHX", "L3Harris Technologies", AssetClass.EQUITY, Broker.ALPACA, "defense"),
    Asset("BA", "Boeing", AssetClass.EQUITY, Broker.ALPACA, "defense"),
]

ENERGY_STOCKS = [
    Asset("XOM", "ExxonMobil", AssetClass.EQUITY, Broker.ALPACA, "energy"),
    Asset("CVX", "Chevron", AssetClass.EQUITY, Broker.ALPACA, "energy"),
    Asset("COP", "ConocoPhillips", AssetClass.EQUITY, Broker.ALPACA, "energy"),
    Asset("OXY", "Occidental Petroleum", AssetClass.EQUITY, Broker.ALPACA, "energy"),
]

COMMODITY_ETFS = [
    Asset("USO", "US Oil Fund", AssetClass.COMMODITY_ETF, Broker.ALPACA, "commodity"),
    Asset("GLD", "SPDR Gold Trust", AssetClass.COMMODITY_ETF, Broker.ALPACA, "commodity"),
    Asset("SLV", "iShares Silver", AssetClass.COMMODITY_ETF, Broker.ALPACA, "commodity"),
    Asset("UNG", "US Natural Gas Fund", AssetClass.COMMODITY_ETF, Broker.ALPACA, "commodity"),
    Asset("DBA", "Invesco Agriculture", AssetClass.COMMODITY_ETF, Broker.ALPACA, "commodity"),
    Asset("URA", "Global X Uranium", AssetClass.COMMODITY_ETF, Broker.ALPACA, "commodity"),
]

INDEX_ETFS = [
    Asset("SPY", "S&P 500 ETF", AssetClass.ETF, Broker.ALPACA, "index"),
    Asset("QQQ", "Nasdaq 100 ETF", AssetClass.ETF, Broker.ALPACA, "index"),
    Asset("IWM", "Russell 2000 ETF", AssetClass.ETF, Broker.ALPACA, "index"),
    Asset("EFA", "MSCI EAFE ETF", AssetClass.ETF, Broker.ALPACA, "index"),
    Asset("VWO", "Emerging Markets ETF", AssetClass.ETF, Broker.ALPACA, "index"),
]

SECTOR_ETFS = [
    Asset("XLE", "Energy Select SPDR", AssetClass.ETF, Broker.ALPACA, "sector"),
    Asset("XLF", "Financial Select SPDR", AssetClass.ETF, Broker.ALPACA, "sector"),
    Asset("ITA", "iShares Aerospace & Defense", AssetClass.ETF, Broker.ALPACA, "sector"),
    Asset("JETS", "US Global Jets ETF", AssetClass.ETF, Broker.ALPACA, "sector"),
]

SAFE_HAVENS = [
    Asset("TLT", "iShares 20+ Year Treasury", AssetClass.ETF, Broker.ALPACA, "safe_haven"),
    Asset("UUP", "Invesco DB US Dollar Index", AssetClass.ETF, Broker.ALPACA, "safe_haven"),
]

# ── Crypto (Alpaca + Binance) ─────────────────────────────────────────────

CRYPTO_ALPACA = [
    Asset("BTC/USD", "Bitcoin", AssetClass.CRYPTO, Broker.ALPACA, "crypto"),
    Asset("ETH/USD", "Ethereum", AssetClass.CRYPTO, Broker.ALPACA, "crypto"),
]

CRYPTO_BINANCE = [
    Asset("PAXGUSDT", "PAX Gold (tokenized gold)", AssetClass.CRYPTO, Broker.BINANCE, "crypto"),
    Asset("BTCUSDT", "Bitcoin (Binance)", AssetClass.CRYPTO, Broker.BINANCE, "crypto"),
    Asset("ETHUSDT", "Ethereum (Binance)", AssetClass.CRYPTO, Broker.BINANCE, "crypto"),
]

# ── Forex (OANDA) ─────────────────────────────────────────────────────────

FOREX_PAIRS = [
    Asset("EUR_USD", "Euro/Dollar", AssetClass.FOREX, Broker.OANDA, "forex"),
    Asset("USD_JPY", "Dollar/Yen", AssetClass.FOREX, Broker.OANDA, "forex"),
    Asset("USD_CHF", "Dollar/Swiss Franc", AssetClass.FOREX, Broker.OANDA, "forex"),
    Asset("GBP_USD", "Pound/Dollar", AssetClass.FOREX, Broker.OANDA, "forex"),
    Asset("USD_ILS", "Dollar/Shekel", AssetClass.FOREX, Broker.OANDA, "forex"),
    Asset("USD_TRY", "Dollar/Turkish Lira", AssetClass.FOREX, Broker.OANDA, "forex"),
    Asset("USD_SAR", "Dollar/Saudi Riyal", AssetClass.FOREX, Broker.OANDA, "forex"),
]

# ── Prediction Markets ────────────────────────────────────────────────────

PREDICTION_MARKETS = [
    Asset("hormuz-closure", "Strait of Hormuz closure", AssetClass.PREDICTION, Broker.POLYMARKET, "prediction"),
    Asset("iran-nuclear", "Iran nuclear weapon use", AssetClass.PREDICTION, Broker.POLYMARKET, "prediction"),
    Asset("oil-above-100", "Oil above $100/bbl", AssetClass.PREDICTION, Broker.POLYMARKET, "prediction"),
    Asset("ceasefire", "Ceasefire by date", AssetClass.PREDICTION, Broker.KALSHI, "prediction"),
    Asset("us-troops-deployed", "US ground troops deployed", AssetClass.PREDICTION, Broker.KALSHI, "prediction"),
]

# ── Full Universe ─────────────────────────────────────────────────────────

ALL_ASSETS: list[Asset] = (
    DEFENSE_STOCKS
    + ENERGY_STOCKS
    + COMMODITY_ETFS
    + INDEX_ETFS
    + SECTOR_ETFS
    + SAFE_HAVENS
    + CRYPTO_ALPACA
    + CRYPTO_BINANCE
    + FOREX_PAIRS
    + PREDICTION_MARKETS
)

ASSETS_BY_SYMBOL: dict[str, Asset] = {a.symbol: a for a in ALL_ASSETS}
ASSETS_BY_BROKER: dict[Broker, list[Asset]] = {}
for _asset in ALL_ASSETS:
    ASSETS_BY_BROKER.setdefault(_asset.broker, []).append(_asset)

ASSETS_BY_CLASS: dict[AssetClass, list[Asset]] = {}
for _asset in ALL_ASSETS:
    ASSETS_BY_CLASS.setdefault(_asset.asset_class, []).append(_asset)
