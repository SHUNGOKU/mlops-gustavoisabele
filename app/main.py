"""API de classificação de spam.

Para rodar:  uvicorn app.main:app --reload
O contrato da API está no README.md.
"""
import os
import time
import json
import logging
from dotenv import load_dotenv
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

import joblib
from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
load_dotenv()
# --- Configuração (vem de variáveis de ambiente, nunca escrita no código) ---
MODEL_VERSION = os.getenv("MODEL_VERSION", "v1")
APP_ENV = os.getenv("APP_ENV", "dev")
API_KEY = os.getenv("API_KEY")  # se vazia, o /predict não exige chave
MODEL_PATH = Path(
    os.getenv("MODEL_PATH", str(Path(__file__).resolve().parent.parent / "model" / "modelo.joblib"))
)
WEB_DIR = Path(__file__).resolve().parent.parent / "front"
# --- Configuração dos logs ---
LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "servico.log"

logger = logging.getLogger("classificador_spam")
logger.setLevel(logging.INFO)
logger.handlers.clear()
logger.propagate = False

# Salva os registros no arquivo
arquivo_logs = logging.FileHandler(LOG_FILE, encoding="utf-8")
arquivo_logs.setFormatter(logging.Formatter("%(message)s"))
logger.addHandler(arquivo_logs)

# Envia os registros para o terminal
console_logs = logging.StreamHandler()
console_logs.setFormatter(logging.Formatter("%(message)s"))
logger.addHandler(console_logs)


def registrar_log(nivel: str, mensagem: str, **detalhes) -> None:
    registro = {
        "hora": datetime.now(timezone.utc).isoformat(),
        "nivel": nivel,
        "mensagem": mensagem,
        "versao": MODEL_VERSION,
        **detalhes,
    }
    logger.log(getattr(logging, nivel.upper()), json.dumps(registro, ensure_ascii=False))


# --- Modelo: carregado uma vez, quando a API inicia ---
modelo = joblib.load(MODEL_PATH)

app = FastAPI(title="API de classificação de spam")


@app.on_event("startup")
async def registrar_inicio():
    registrar_log(
        nivel="INFO",
        mensagem="servico iniciado",
        rota="/",
        status=200
    )


# --- Métricas de operação ---
metricas = {
    "requisicoes": 0,
    "erros_5xx": 0,
    "tempo_total_ms": 0.0,
    "latencia_media_ms": 0.0,
}

@app.middleware("http")
async def registrar_metricas(request: Request, call_next):
    inicio = time.perf_counter()

    try:
        response = await call_next(request)
    except Exception as exc:
        tempo_ms = (time.perf_counter() - inicio) * 1000

        registrar_log(
            nivel="ERROR",
            mensagem="falha ao processar requisicao",
            rota=request.url.path,
            status=500,
            ms=tempo_ms,
            erro=str(exc)
        )

        if request.url.path in ["/health", "/predict"]:
            metricas["requisicoes"] += 1
            metricas["erros_5xx"] += 1
            metricas["tempo_total_ms"] += tempo_ms
            metricas["latencia_media_ms"] = (
                metricas["tempo_total_ms"] / metricas["requisicoes"]
            )

        raise

    if request.url.path in ["/health", "/predict"]:
        tempo_ms = (time.perf_counter() - inicio) * 1000

        registrar_log(
            nivel=(
    "ERROR" if response.status_code >= 500
    else "WARNING" if response.status_code >= 400
    else "INFO"
),
            mensagem="requisicao finalizada",
            rota=request.url.path,
            status=response.status_code,
            ms=tempo_ms
        )

        metricas["requisicoes"] += 1

        if response.status_code >= 500:
            metricas["erros_5xx"] += 1

        metricas["tempo_total_ms"] += tempo_ms
        metricas["latencia_media_ms"] = (
            metricas["tempo_total_ms"] / metricas["requisicoes"]
        )

    return response


class Mensagem(BaseModel):
    texto: str = Field(min_length=1, max_length=2000)


def verificar_chave(x_api_key: Optional[str] = Header(default=None)):
    """Se API_KEY estiver definida, exige o cabeçalho X-API-Key igual a ela."""
    if API_KEY and x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="chave de API inválida ou ausente")

@app.get("/metrics")
def obter_metricas():
    return {
        "requisicoes": metricas["requisicoes"],
        "erros_5xx": metricas["erros_5xx"],
        "latencia_media_ms": round(metricas["latencia_media_ms"], 2)
    }
@app.get("/health")
def health():
    return {"status": "ok", "versao": MODEL_VERSION, "ambiente": APP_ENV}


@app.post("/predict", dependencies=[Depends(verificar_chave)])
def predict(msg: Mensagem):
    texto = msg.texto.strip()
    if not texto:
        raise HTTPException(status_code=422, detail="o texto não pode ser vazio")
    probabilidades = modelo.predict_proba([texto])[0]
    indice = probabilidades.argmax()
    return {
        "rotulo": str(modelo.classes_[indice]),
        "probabilidade": round(float(probabilidades[indice]), 2),
        "versao": MODEL_VERSION,
    }
# --- Página web: servida pela própria API (sem CORS) ---
# Fica por último para não "engolir" as rotas acima.
if WEB_DIR.is_dir():
    app.mount("/", StaticFiles(directory=WEB_DIR, html=True), name="front")