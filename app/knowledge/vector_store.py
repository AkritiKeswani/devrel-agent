import pinecone
from typing import List, Dict, Any, Optional
import structlog
from app.core.config import settings
import openai
from datetime import datetime

logger = structlog.get_logger()

class VectorStore:
    """Pinecone vector store for knowledge base management"""
    
    def __init__(self):
        self.index_name = settings.PINECONE_INDEX_NAME
        self.embedding_model = "text-embedding-ada-002"
        
        # Initialize Pinecone
        pinecone.init(
            api_key=settings.PINECONE_API_KEY,
            environment=settings.PINECONE_ENVIRONMENT
        )
        
        # Initialize OpenAI
        openai.api_key = settings.OPENAI_API_KEY
        
        # Get or create index
        if self.index_name not in pinecone.list_indexes():
            self._create_index()
        
        self.index = pinecone.Index(self.index_name)
        logger.info(f"Initialized Pinecone index: {self.index_name}")
    
    def _create_index(self):
        """Create Pinecone index with appropriate configuration"""
        pinecone.create_index(
            name=self.index_name,
            dimension=1536,  # OpenAI ada-002 embedding dimension
            metric="cosine"
        )
        logger.info(f"Created Pinecone index: {self.index_name}")
    
    async def add_document(self, 
                          company_id: str,
                          title: str,
                          content: str,
                          document_type: str,
                          source_url: Optional[str] = None,
                          metadata: Optional[Dict[str, Any]] = None) -> str:
        """Add a document to the vector store"""
        try:
            # Generate embedding
            embedding = await self._get_embedding(content)
            
            # Prepare metadata
            vector_metadata = {
                "company_id": company_id,
                "title": title,
                "document_type": document_type,
                "source_url": source_url,
                "created_at": datetime.utcnow().isoformat(),
                **(metadata or {})
            }
            
            # Generate unique ID
            vector_id = f"{company_id}_{document_type}_{datetime.utcnow().timestamp()}"
            
            # Upsert to Pinecone
            self.index.upsert(
                vectors=[(vector_id, embedding, vector_metadata)]
            )
            
            logger.info(f"Added document to vector store: {title}")
            return vector_id
            
        except Exception as e:
            logger.error(f"Failed to add document to vector store: {e}")
            raise
    
    async def search_documents(self, 
                              company_id: str,
                              query: str,
                              top_k: int = 5,
                              filter_metadata: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Search for relevant documents"""
        try:
            # Generate query embedding
            query_embedding = await self._get_embedding(query)
            
            # Prepare filter
            filter_dict = {"company_id": company_id}
            if filter_metadata:
                filter_dict.update(filter_metadata)
            
            # Search in Pinecone
            results = self.index.query(
                vector=query_embedding,
                top_k=top_k,
                include_metadata=True,
                filter=filter_dict
            )
            
            # Format results
            documents = []
            for match in results.matches:
                documents.append({
                    "id": match.id,
                    "score": match.score,
                    "metadata": match.metadata
                })
            
            logger.info(f"Found {len(documents)} relevant documents for query: {query}")
            return documents
            
        except Exception as e:
            logger.error(f"Failed to search documents: {e}")
            raise
    
    async def delete_document(self, vector_id: str) -> bool:
        """Delete a document from the vector store"""
        try:
            self.index.delete(ids=[vector_id])
            logger.info(f"Deleted document from vector store: {vector_id}")
            return True
        except Exception as e:
            logger.error(f"Failed to delete document: {e}")
            return False
    
    async def update_document(self, 
                            vector_id: str,
                            content: str,
                            metadata: Optional[Dict[str, Any]] = None) -> bool:
        """Update a document in the vector store"""
        try:
            # Generate new embedding
            embedding = await self._get_embedding(content)
            
            # Get existing metadata
            existing = self.index.fetch(ids=[vector_id])
            if not existing.vectors:
                return False
            
            existing_metadata = existing.vectors[vector_id].metadata
            
            # Update metadata
            updated_metadata = {**existing_metadata}
            if metadata:
                updated_metadata.update(metadata)
            updated_metadata["updated_at"] = datetime.utcnow().isoformat()
            
            # Upsert updated vector
            self.index.upsert(
                vectors=[(vector_id, embedding, updated_metadata)]
            )
            
            logger.info(f"Updated document in vector store: {vector_id}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to update document: {e}")
            return False
    
    async def _get_embedding(self, text: str) -> List[float]:
        """Generate embedding for text using OpenAI"""
        try:
            response = openai.Embedding.create(
                input=text,
                model=self.embedding_model
            )
            return response['data'][0]['embedding']
        except Exception as e:
            logger.error(f"Failed to generate embedding: {e}")
            raise
    
    async def get_company_documents(self, 
                                   company_id: str,
                                   document_type: Optional[str] = None,
                                   limit: int = 100) -> List[Dict[str, Any]]:
        """Get all documents for a company"""
        try:
            filter_dict = {"company_id": company_id}
            if document_type:
                filter_dict["document_type"] = document_type
            
            # Use a dummy query to get all documents
            dummy_embedding = [0.0] * 1536  # Zero vector
            
            results = self.index.query(
                vector=dummy_embedding,
                top_k=limit,
                include_metadata=True,
                filter=filter_dict
            )
            
            documents = []
            for match in results.matches:
                documents.append({
                    "id": match.id,
                    "metadata": match.metadata
                })
            
            return documents
            
        except Exception as e:
            logger.error(f"Failed to get company documents: {e}")
            raise

# Global vector store instance
vector_store = VectorStore() 