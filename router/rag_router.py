from session.chroma_session import collection
from fastapi import APIRouter, HTTPException, File, Form, UploadFile, Depends, status
from fastapi.responses import JSONResponse
from security.security import get_curr_user
from typing import Optional 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config.config import GEMINI_API_KEY
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.messages import HumanMessage, SystemMessage


rag_router = APIRouter()

@rag_router.post("/rag")
async def get_rag_chain(
    prompt: str = Form(...),
    doc: Optional[UploadFile] = File(None),
    current_user = Depends(get_curr_user)
):
    if not current_user.get("sub"):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    # embedded if docs is present
    text = None 
    if doc:
        content = await doc.read()
        text = content.decode('utf-8')
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=100, 
            chunk_overlap=0
        )
        chunks = []
        chunks = text_splitter.split_text(text)
        collection.add(
            ids=[i for i in chunks],
            documents=chunks
        )
    # query and retrieve
    result = collection.query(
        query_texts=prompt,
        n_results=3
    )
    # call the agent
    model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    max_tokens=None,
    timeout=None,
    max_retries=2,
    GEMINI_API_KEY=GEMINI_API_KEY
    )
    messages = [
    SystemMessage(content="""
        You are a helpful RAG assistant.
        Answer the user's question using the provided context.
        Summarize the information politely and clearly.
        If the answer is not available in the context,
        tell the user you couldn't find it in the document.
    """),
    HumanMessage(content=f"""
        Context:
        {result}

        User Question:
        {prompt}
    """)
    ]
    response = await model.ainvoke(
    messages
    )
    return JSONResponse(status_code=status.HTTP_200_OK, content={
        "response": response.content
    })
