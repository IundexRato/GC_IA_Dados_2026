from sqlmodel import SQLModel, create_engine, Session
from sqlalchemy import event

DATABASE_URL = "sqlite:///westeros.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

def criar_banco():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

@event.listens_for(engine, "connect")
def ativar_chaves_estrangeiras(
    dbapi_connection,
    connection_record
):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()
