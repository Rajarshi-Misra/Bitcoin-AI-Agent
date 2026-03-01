from datetime import datetime
from enum import Enum
from sqlalchemy import Float, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from bitcoin_agent.db.base import Base


class TransactionType(str, Enum):
    BUY = "buy"
    SELL = "sell"

class PortfolioTransaction(Base):
    __tablename__ = "portfolio_transactions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    btc_amount: Mapped[float] = mapped_column(Float, nullable=False)
    price_inr: Mapped[float] = mapped_column(Float, nullable=False)

    transaction_type: Mapped[str] = mapped_column(String(10), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, nullable=False
    )
    user: Mapped["User"] = relationship(#type:ignore
        "User",
        back_populates="transactions",
    )