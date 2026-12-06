from fastapi import FastAPI
from fastapi.responses import JSONResponse
import uvicorn
from router.user_router import user_router
from router.rag_router import rag_router
from fastapi.middleware.cors import CORSMiddleware

origins = [
    "http://localhost:3000",
]

app = FastAPI(
    title="RAG Application"
    )
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(user_router)
app.include_router(rag_router)

@app.get("/health")
def get_health():
    return JSONResponse(status_code=200, content={
        "response": "healthy"
    })


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)