from langchain_community.vectorstores import Chroma 
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
class VectorStore():
    def __init__(self):
        self.embedding_model=HuggingFaceEmbeddings(
            model_name="google/embeddinggemma-300m"
        )
        self.db = Chroma(
            persist_directory="ChromaDB",
            embedding_function=self.embedding_model
        )

    def createDB(self,chunks):
        docs=[Document
              (page_content=chunk.text,
               metadata={
                    "start": chunk.start,
                    "end": chunk.end 
                         }) for chunk in chunks ]
        self.db= Chroma.from_documents(
            documents=docs,
            embedding=self.embedding_model,
            persist_directory="ChromaDB"
        )
        self.db.persist()
        return{
            "message":"database created !"
        }
    def searchQuery(self,userquery):
        relevantScript=self.db.similarity_search(
            query=userquery,
            k=3
        )
        return relevantScript