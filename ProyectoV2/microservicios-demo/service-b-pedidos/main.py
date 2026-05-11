from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import os
import logging
from database import get_db

app = FastAPI(title="Service B - Pedidos")
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.get("/ready")
async def ready():
    try:
        db = get_db()
        db.command('ping')
        return {"status": "ready"}
    except Exception as e:
        logger.error(f"Database not ready: {e}")
        raise HTTPException(status_code=503, detail="Database not ready")

@app.get("/pedidos")
async def list_pedidos():
    return {"pedidos": [], "total": 0}

@app.post("/pedidos")
async def create_pedido(pedido: dict):
    return {"id": 1, "usuario_id": pedido.get("usuario_id"), "estado": "pendiente"}

@app.get("/pedidos/{pedido_id}")
async def get_pedido(pedido_id: int):
    return {"id": pedido_id, "usuario_id": 1, "estado": "completado"}

@app.put("/pedidos/{pedido_id}")
async def update_pedido(pedido_id: int, updates: dict):
    return {"id": pedido_id, "estado": updates.get("estado")}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
