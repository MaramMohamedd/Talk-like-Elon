import os
import time
import threading
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from huggingface_hub import hf_hub_download
from llama_cpp import Llama
from pydantic import BaseModel, Field, field_validator

from app import config

state = {}
lock = threading.Lock()  # llama.cpp handles one generation at a time


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load the model ONCE at startup (not inside a request)
    model_path = hf_hub_download(repo_id=config.HF_REPO_ID,
                                 filename=config.GGUF_FILENAME)
    state["llm"] = Llama(
        model_path=model_path,
        n_ctx=config.N_CTX,
        n_threads=os.cpu_count(),
        last_n_tokens_size=config.REPEAT_LAST_N,
        verbose=False,
    )
    yield
    state.clear()


app = FastAPI(title="Talk Like Elon", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=2000)
    max_new_tokens: int = Field(256, ge=1, le=512)
    temperature: float = Field(0.7, ge=0, le=1.5)
    seed: Optional[int] = None

    @field_validator("question")
    @classmethod
    def not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("question must not be empty")
        return v


class ChatResponse(BaseModel):
    answer: str
    latency_ms: int


@app.get("/health")
def health():
    return {
        "status": "ok",
        "model": config.HF_REPO_ID,
        "base_model": config.BASE_MODEL,
        "quantization": config.QUANTIZATION,
    }


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    start = time.perf_counter()
    kwargs = dict(
        messages=[
            {"role": "system", "content": config.SYSTEM_PROMPT},
            {"role": "user", "content": req.question},   # no history
        ],
        max_tokens=req.max_new_tokens,
        temperature=req.temperature,
        repeat_penalty=config.REPEAT_PENALTY,
    )
    if req.seed is not None:
        kwargs["seed"] = req.seed

    with lock:
        out = state["llm"].create_chat_completion(**kwargs)

    answer = out["choices"][0]["message"]["content"].strip()
    latency_ms = int((time.perf_counter() - start) * 1000)
    return ChatResponse(answer=answer, latency_ms=latency_ms)