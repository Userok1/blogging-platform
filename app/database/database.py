from sqlalchemy import create_engine
from sqlalchemy.orm import Session, DeclarativeBase, sessionmaker
from app.config import app_config


# sqlite_url = "sqlite:///blogposts.db"

# connect_args = {"check_same_thread": False} # Active when running with sqlite

engine = create_engine(
    url=app_config.POSTGRESQL_URL,
    echo=True,
    # connect_args=connect_args,
)


def get_db():
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()


class Base(DeclarativeBase):
    pass


if __name__ == "__main__":
    pass