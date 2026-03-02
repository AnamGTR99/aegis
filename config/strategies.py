"""Strategy parameters and CSE weights — all tunables for the trading logic.

Reference: core_architecture.md Sections 5, 6, 10.
"""

from __future__ import annotations

from dataclasses import dataclass, field


# ── CSE Engine Weights ────────────────────────────────────────────────────

@dataclass(frozen=True)
class CSEWeights:
    """Composite Signal Engine fusion weights. Must sum to 1.0."""

    geopolitical: float = 0.35   # GIE
    technical: float = 0.25      # TAE
    historical: float = 0.20     # HPME
    prediction: float = 0.20     # PME

    def __post_init__(self) -> None:
        total = self.geopolitical + self.technical + self.historical + self.prediction
        if abs(total - 1.0) > 0.001:
            raise ValueError(f"CSE weights must sum to 1.0, got {total}")


# ── Risk Management Parameters ────────────────────────────────────────────

@dataclass(frozen=True)
class RiskParams:
    """Portfolio-level risk limits. From architecture Section 10."""

    max_position_pct: float = 0.15          # 15% per position
    max_sector_pct: float = 0.35            # 35% per sector
    max_total_exposure_pct: float = 0.80    # 80% total (20% always cash)
    max_drawdown_pct: float = -0.15         # -15% from peak equity → close all, pause 24h
    max_prediction_bet_pct: float = 0.05    # 5% per prediction market position
    max_correlation: float = 0.70           # Force diversification above this
    min_confidence: float = 0.60            # Minimum confidence for any trade

    # Per-broker allocation caps
    max_alpaca_pct: float = 0.60
    max_oanda_pct: float = 0.15
    max_binance_pct: float = 0.10
    max_polymarket_pct: float = 0.10
    max_kalshi_pct: float = 0.05


# ── Circuit Breakers ──────────────────────────────────────────────────────

@dataclass(frozen=True)
class CircuitBreakers:
    """Hard stops that override all other logic."""

    vix_reduce_threshold: float = 60.0          # VIX > 60 → reduce all 50%
    oil_regime_switch_price: float = 120.0       # Oil > $120 → supply-shock regime
    single_day_loss_close_all: float = -0.10     # -10% in one day → close everything
    consecutive_loss_threshold: int = 3          # 3 losses → reduce size 50%
    consecutive_loss_confidence: float = 0.75    # Raise min confidence after losses
    max_escalation_standby: int = 8              # Escalation 8 → STANDBY, no new trades


# ── Per-Strategy Configuration ────────────────────────────────────────────

@dataclass(frozen=True)
class EscalationMomentumConfig:
    """Trades escalation direction — long defense/energy on escalation, short on de-escalation."""

    escalation_long_threshold: int = 5
    escalation_short_threshold: int = 3
    position_size: str = "medium"
    stop_loss_pct: float = 0.04
    take_profit_pct: float = 0.12
    timeframe: str = "1-5 days"


@dataclass(frozen=True)
class BloodInStreetsConfig:
    """Contrarian buy on maximum fear / panic selling."""

    fear_threshold: float = -0.85   # FinBERT aggregate sentiment
    vix_threshold: float = 35.0
    drawdown_trigger: float = -0.05  # Market drawdown from recent peak
    position_size: str = "large"
    stop_loss_pct: float = 0.06
    take_profit_pct: float = 0.15
    timeframe: str = "5-20 days"


@dataclass(frozen=True)
class SupplyShockConfig:
    """Trades commodity supply disruptions (oil, gas, shipping)."""

    disruption_probability_threshold: float = 0.40
    oil_spike_threshold_pct: float = 0.05
    position_size: str = "medium"
    stop_loss_pct: float = 0.05
    take_profit_pct: float = 0.20
    timeframe: str = "1-4 weeks"


@dataclass(frozen=True)
class DefenseRotationConfig:
    """Rotates into defense sector on escalation."""

    escalation_entry_threshold: int = 4
    position_size: str = "medium"
    stop_loss_pct: float = 0.04
    take_profit_pct: float = 0.10
    timeframe: str = "1-4 weeks"


@dataclass(frozen=True)
class ReconstructionConfig:
    """Buys reconstruction / recovery plays when conflict shows signs of resolution."""

    de_escalation_threshold: int = 3  # Escalation dropping below this
    resolution_phase_required: bool = True
    position_size: str = "medium"
    stop_loss_pct: float = 0.05
    take_profit_pct: float = 0.15
    timeframe: str = "2-8 weeks"


@dataclass(frozen=True)
class PredictionArbitrageConfig:
    """Trades mispricing between prediction markets and spot markets."""

    mispricing_threshold: float = 0.10  # 10% divergence
    velocity_threshold: float = 0.05    # 5% per hour rate of change
    position_size: str = "small"
    stop_loss_pct: float = 0.03
    take_profit_pct: float = 0.08
    timeframe: str = "1-7 days"


@dataclass(frozen=True)
class CommodityWarBasketConfig:
    """Long commodity basket during active conflict."""

    escalation_entry_threshold: int = 5
    basket_symbols: list[str] = field(
        default_factory=lambda: ["USO", "GLD", "SLV", "UNG", "DBA", "URA"]
    )
    position_size: str = "medium"
    stop_loss_pct: float = 0.05
    take_profit_pct: float = 0.15
    timeframe: str = "1-4 weeks"


@dataclass(frozen=True)
class SafeHavenFlightConfig:
    """Rotates into safe havens (gold, treasuries, USD, CHF, JPY) on uncertainty."""

    uncertainty_threshold: float = 0.70
    vix_threshold: float = 30.0
    position_size: str = "medium"
    stop_loss_pct: float = 0.03
    take_profit_pct: float = 0.08
    timeframe: str = "1-2 weeks"


# ── Master Strategy Config ────────────────────────────────────────────────

@dataclass
class StrategyConfig:
    """All strategy parameters in one place."""

    cse_weights: CSEWeights = field(default_factory=CSEWeights)
    risk: RiskParams = field(default_factory=RiskParams)
    circuit_breakers: CircuitBreakers = field(default_factory=CircuitBreakers)

    escalation_momentum: EscalationMomentumConfig = field(default_factory=EscalationMomentumConfig)
    blood_in_streets: BloodInStreetsConfig = field(default_factory=BloodInStreetsConfig)
    supply_shock: SupplyShockConfig = field(default_factory=SupplyShockConfig)
    defense_rotation: DefenseRotationConfig = field(default_factory=DefenseRotationConfig)
    reconstruction: ReconstructionConfig = field(default_factory=ReconstructionConfig)
    prediction_arbitrage: PredictionArbitrageConfig = field(default_factory=PredictionArbitrageConfig)
    commodity_war_basket: CommodityWarBasketConfig = field(default_factory=CommodityWarBasketConfig)
    safe_haven_flight: SafeHavenFlightConfig = field(default_factory=SafeHavenFlightConfig)


# Singleton-style default config
DEFAULT_STRATEGY_CONFIG = StrategyConfig()
