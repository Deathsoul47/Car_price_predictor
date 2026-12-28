import os
from datetime import datetime, timezone

from dotenv import load_dotenv
from sqlalchemy import DateTime, Float, JSON, String, URL, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if DATABASE_URL:
    engine = create_engine(DATABASE_URL)
else:
    DATABASE_URL = URL.create(
        "postgresql+psycopg",
        username=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host="127.0.0.1",
        port=5432,
        database=os.getenv("POSTGRES_DB"),
    )
    engine = create_engine(DATABASE_URL)


class Base(DeclarativeBase):
    pass


class Prediction(Base):
    __tablename__ = "predictions"

    id: Mapped[int] = mapped_column(primary_key=True)
    condition: Mapped[str] = mapped_column(String(8), nullable=False)
    inputs: Mapped[dict] = mapped_column(JSON, nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )


def create_tables():
    Base.metadata.create_all(engine)


def save_prediction(condition, inputs, price):
    with Session(engine) as session:
        prediction = Prediction(condition=condition, inputs=inputs, price=price)
        session.add(prediction)
        session.commit()
        session.refresh(prediction)
        return prediction.id


def _prediction_dict(prediction):
    return {
        "id": prediction.id,
        "condition": prediction.condition,
        "inputs": prediction.inputs,
        "price": prediction.price,
        "created_at": prediction.created_at,
    }


def list_predictions(page, size, condition=None):
    statement = select(Prediction).order_by(Prediction.id.desc())
    if condition is not None:
        statement = statement.where(Prediction.condition == condition)
    statement = statement.offset((page - 1) * size).limit(size)

    with Session(engine) as session:
        predictions = session.scalars(statement).all()
        return [_prediction_dict(prediction) for prediction in predictions]


def get_prediction(id):
    with Session(engine) as session:
        prediction = session.get(Prediction, id)
        return _prediction_dict(prediction) if prediction is not None else None


def delete_prediction(id):
    with Session(engine) as session:
        prediction = session.get(Prediction, id)
        if prediction is None:
            return False
        session.delete(prediction)
        session.commit()
        return True
