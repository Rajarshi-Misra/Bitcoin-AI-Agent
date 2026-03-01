from sqlalchemy.orm import Session
from bitcoin_agent.models.portfolio import PortfolioTransaction
from sqlalchemy import func

class PortfolioTool:

    def __init__(self, db: Session):
        self.db = db

    def add_transaction(self, user_id: int, amount: float, price: float):
        tx = PortfolioTransaction(
            user_id=user_id,
            btc_amount=amount,
            price_inr=price,
            type="buy"
        )
        self.db.add(tx)
        self.db.commit()

        total = (
            self.db.query(func.sum(PortfolioTransaction.btc_amount))
            .filter(PortfolioTransaction.user_id == user_id)
            .scalar()
            or 0
        )

        return f"Transaction recorded. Current holdings: {total} BTC"