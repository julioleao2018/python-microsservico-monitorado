from fastapi import APIRouter
from app.use_cases.processamento import executar_processamento

router = APIRouter()

@router.get("/processar")
def processar():
    return executar_processamento()