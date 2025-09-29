from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker

from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import Relationship
DATABASE_URL = "sqlite:///relacoes.db"

engine = create_engine(DATABASE_URL,echo=True, future=True)
Base= declarative_base()
Session= sessionmaker(bind=engine, future =True)
print("feito com sucesso")


Session= Session()

class Loja(Base):
    __tablename__="lojas"
    id = Column(Integer,primary_key=True)
    nome = Column(String, nullable=False)
    endereco = Column(String)
    gerente= Column(String)

    vendedores= Relationship("vendedor", back_populates="loja")
    
class Vendedor(Base):
    __tablename__="vendedores"
    id = Column(Integer,primary_key=True)
    nome = Column(String, nullable=False)
    loja_id = Column(Integer, ForeignKey("lojas.id"))

    loja= Relationship("lojas", back_populates="vendedores")
    vendas= Relationship("vendas", back_populates="vendedor")
    
class Venda(Base):
    __tablename__="vendas"
    id = Column(Integer,primary_key = True)
    carro = Column(String, nullable=False)
    valor= Column(Float, nullable=False)
    comissao = Column(Float, nullable=False)
    vendedor_id = Column(Integer, ForeignKey("vendedores.id"))

    vendedor = Relationship("vendedor", back_populates="vendedores")

    # Criaer tabela no banco
    Base.metadata.create_all(engine)

