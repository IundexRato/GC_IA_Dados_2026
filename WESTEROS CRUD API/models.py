from sqlmodel import SQLModel, Field, Relationship

class CasaBase(SQLModel):
    nome: str
    lema: str
    regiao: str

class Casa(CasaBase, table=True):
    id: int | None = Field(default=None, primary_key=True)

    personagens: list["Personagem"] = Relationship(
        back_populates="casa"
    )

class CasaCreate(CasaBase):
    pass

class CasaRead(CasaBase):
    id: int

class PersonagemBase(SQLModel):
    nome: str
    titulo: str | None = None
    idade: int | None = Field(default=None, ge=0)
    vivo: bool = True

class Personagem(PersonagemBase, table=True):
    id: int | None = Field(default=None, primary_key=True)

    casa_id: int = Field(foreign_key="casa.id")

    casa: Casa = Relationship(
        back_populates="personagens"
    )

class PersonagemCreate(PersonagemBase):
    casa_id: int

class PersonagemRead(PersonagemBase):
    id: int
    casa_id: int
    casa: CasaRead
