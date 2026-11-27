"""Offline market quote interface. No live price providers enabled."""
from dataclasses import dataclass
from decimal import Decimal
from typing import Optional, Protocol

CURRENCIES = frozenset(("DZUV", "AUZV", "SEZQ", "DPZE", "ASVR", "BTC"))

@dataclass(frozen=True)
class MarketQuote:
    currency: str
    denomination: str
    price: Optional[Decimal]
    observed_at: Optional[int]
    source: Optional[str]
    status: str

class PriceProvider(Protocol):
    def quote(self, currency: str, denomination: str) -> MarketQuote: ...

class DisabledProvider:
    def quote(self, currency: str, denomination: str = "GBP") -> MarketQuote:
        if currency not in CURRENCIES or denomination not in ("GBP", "USD", "EUR", "BTC"):
            raise ValueError("unsupported currency or denomination")
        return MarketQuote(currency, denomination, None, None, None, "unavailable")
