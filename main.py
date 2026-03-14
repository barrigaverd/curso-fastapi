from fastapi import FastAPI, HTTPException
from models import Despesa

app = FastAPI()

db = [

]

@app.get("/")
async def read_root():
    return {"mensagem": "Bem-vindo à API de Despesas Pessoais"}

@app.post("/despesas")
async def criar_despesa(nova_despesa: Despesa):
    if not db:
        nova_despesa.id = 1
    else:
        nova_despesa.id = db[-1].id + 1

    db.append(nova_despesa)
    return nova_despesa

@app.get("/despesas")
async def listar_despesas():
    return db

@app.get("/despesas/{despesa_id}")
async def obter_despesa(despesa_id: int):
    for despesa in db:
        if despesa.id == despesa_id:
            return despesa
    raise HTTPException(status_code=404, detail="Despesa não foi encontrada!")

@app.delete("/despesas/{despesa_id}")
async def remover_despesa(despesa_id: int):
    for despesa in db:
        if despesa.id == despesa_id:
            db.remove(despesa)
            return {"mensagem": "Despesa removida com sucesso!"}
    
    raise HTTPException(status_code=404, detail="Despesa não foi encontrada!")

@app.put("/despesas/{despesa_id}")
async def atualizar_despesa(despesa_id: int, despesa_atualizada: Despesa):
    for despesa in db:
        if despesa.id == despesa_id:
            despesa.descricao = despesa_atualizada.descricao
            despesa.valor = despesa_atualizada.valor
            despesa.categoria = despesa_atualizada.categoria
            despesa.paga = despesa_atualizada.paga
            return despesa
    raise HTTPException(status_code=404, detail="Despesa não foi encontrada!")