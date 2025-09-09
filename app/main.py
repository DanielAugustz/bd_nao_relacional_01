import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from fastapi import FastAPI

app = FastAPI()
client = AsyncIOMotorClient("mongodb://localhost:27017/")

db = client.db 
collection = db.users

@app.get("/users/")
def busca_usuarios(collection):
    for usuario in collection.find():
        print(usuario["nome"])

@app.get("/users/{nome}")
def busca_usuarios(collection, nome):
    usuario = collection.find_one({"nome": nome})
    print(usuario["nome"])


@app.post("/users/cadastrar")
def cadastra_usuario(collection, novo_usuario):
    if not collection.find_one({"nome": novo_usuario['nome']}):
        inserido = collection.insert_one(novo_usuario)
        print(f"\no  usuario foi inserido com id {inserido.inserted_id}\n")
    else:
        print("ja existe um usuario com esse nome")

@app.delete("/users/{nome}")
def deletar_ficha(collection, nome):
    if collection.delete_one({"nome":nome}):
        print("o usuario foi deletado")
    else:
        print("não foi possivel deletar o usuario")

@app.put("/users/atualizar/{valor}")
def atualiza_ficha(collection, nome, atributo, valor):
    collection.update_one({"nome": nome}, {"$set": {atributo:valor}})

usuario00 = {
    "nome": "João Silva",
    "email": "joao.silva@email.com",
    "idade": 30,
    "is_active": True
  }
usuario01 = {
    "nome": "Maria Souza",
    "email": "maria.souza@email.com",
    "idade": 25,
    "is_active": False
  }
usuario02 = {
    "nome": "Carlos Oliveira",
    "email": "carlos.oliveira@email.com",
    "idade": 45,
    "is_active": True
  }

cadastra_usuario(usuario00)
cadastra_usuario(usuario01)
cadastra_usuario(usuario02)