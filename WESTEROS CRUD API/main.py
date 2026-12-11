from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Response, Depends, Query
from sqlmodel import Session, select
from sqlalchemy.orm import selectinload
from database import engine, criar_banco, get_session
from models import (
    Casa,
    CasaCreate,
    CasaRead,
    Personagem,
    PersonagemCreate,
    PersonagemRead
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_banco()
    yield

app = FastAPI(
    title="Westeros API",
    description="API para gerenciamento de personagens e casas de Westeros.",
    version="2.0.0",
    lifespan=lifespan
)

@app.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo à Cidadela de Westeros!",
        "status": "online"
    }

@app.post("/casas", response_model=CasaRead, status_code=201)
def cadastrar_casa(
    casa: CasaCreate,
    session: Session = Depends(get_session)
):
    nova_casa = Casa.model_validate(casa)

    session.add(nova_casa)
    session.commit()
    session.refresh(nova_casa)

    return nova_casa

@app.get("/casas", response_model=list[CasaRead])
def listar_casas(
    session: Session = Depends(get_session)
):
    casas = session.exec(
        select(Casa)
    ).all()

    return casas

@app.post(
    "/personagens",
    response_model=PersonagemRead,
    status_code=201
)
def cadastrar_personagem(
    personagem: PersonagemCreate,
    session: Session = Depends(get_session)
):
    casa = session.get(Casa, personagem.casa_id)

    if casa is None:
        raise HTTPException(
            status_code=404,
            detail="Casa não encontrada"
        )

    novo_personagem = Personagem.model_validate(personagem)

    session.add(novo_personagem)
    session.commit()
    session.refresh(novo_personagem)

    resultado = session.exec(
        select(Personagem)
        .options(selectinload(Personagem.casa))
        .where(Personagem.id == novo_personagem.id)
    ).one()

    return resultado

@app.get("/personagens", response_model=list[PersonagemRead])
def listar_personagens(
    casa: str | None = None,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    session: Session = Depends(get_session)
):
    consulta = (
        select(Personagem)
        .join(Casa)
        .options(selectinload(Personagem.casa))
    )

    if casa:
        consulta = consulta.where(Casa.nome == casa)

    consulta = consulta.offset(offset).limit(limit)

    personagens = session.exec(consulta).all()

    return personagens

@app.get("/personagens/{id}", response_model=PersonagemRead)
def buscar_personagem(
    id: int,
    session: Session = Depends(get_session)
):
    personagem = session.exec(
        select(Personagem)
        .options(selectinload(Personagem.casa))
        .where(Personagem.id == id)
    ).first()

    if personagem is None:
        raise HTTPException(
            status_code=404,
            detail="Personagem não encontrado"
        )

    return personagem

@app.put("/personagens/{id}", response_model=PersonagemRead)
def atualizar_personagem(
    id: int,
    novos_dados: PersonagemCreate,
    session: Session = Depends(get_session)
):
    personagem = session.get(Personagem, id)

    if personagem is None:
        raise HTTPException(
            status_code=404,
            detail="Personagem não encontrado"
        )

    casa = session.get(Casa, novos_dados.casa_id)

    if casa is None:
        raise HTTPException(
            status_code=404,
            detail="Casa não encontrada"
        )

    dados = novos_dados.model_dump()

    for campo, valor in dados.items():
        setattr(personagem, campo, valor)

    session.add(personagem)
    session.commit()

    resultado = session.exec(
        select(Personagem)
        .options(selectinload(Personagem.casa))
        .where(Personagem.id == id)
    ).one()

    return resultado

@app.delete("/personagens/{id}", status_code=204)
def deletar_personagem(
    id: int,
    session: Session = Depends(get_session)
):
    personagem = session.get(Personagem, id)

    if personagem is None:
        raise HTTPException(
            status_code=404,
            detail="Personagem não encontrado"
        )

    session.delete(personagem)
    session.commit()

    return Response(status_code=204)
