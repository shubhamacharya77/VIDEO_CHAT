from fastapi import APIRouter 
from langchain_groq import ChatGroq
from pydantic import BaseModel
from service.vectorDB import VectorStore
from service.prompts import Prompts
import os 
from dotenv import load_dotenv
load_dotenv()
router=APIRouter()

class Payload(BaseModel):
        question:str
        chat_history:list
                   

@router.post("/user_query")
def user_query(payload:Payload):
        chat_model=ChatGroq(
                model="llama-3.1-8b-instant",
                api_key=os.getenv("GROQ_API_KEY")
        )
        relevantScript=VectorStore().searchQuery(payload.question)
        prompt=Prompts().systemPrompt()

        chain=prompt|chat_model
        response=chain.invoke({
                "history":payload.chat_history,
                "transcript":relevantScript,
                "question":payload.question
        })
        return{ 
            "response": response.content

        }


    
