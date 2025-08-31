from fastapi import APIRouter
from langchain_core.runnables import RunnableConfig

from app.api.v1.payloads.dto import DocumentProcessingRequestDTO, WorkflowResponseDTO
from app.api.v1.mappers import dto_to_domain_request, domain_to_dto_response
from app.internal.workflows.document_processing.entrypoint import process_documents

# Router for LangGraph workflow endpoints
workflows = APIRouter()

@workflows.post("/process-documents", response_model=WorkflowResponseDTO)
async def process_documents_endpoint(request: DocumentProcessingRequestDTO) -> WorkflowResponseDTO:
    """
    Process documents using LangGraph workflow.
    
    This endpoint demonstrates how to use LangGraph functional API with:
    - Document processing workflows
    - Configurable payload providers (Ollama/Gemini)
    - Structured output payloads
    - Checkpoint-based persistence
    """
    # Convert API DTO to domain payload
    domain_request = dto_to_domain_request(request)
    
    # Execute workflow with domain payload
    domain_result = await process_documents.ainvoke(
        domain_request,
        # The checkpointer requires the thread_id to identify the state
        RunnableConfig(configurable={"thread_id": domain_request.thread_id})
    )
    
    # Convert domain payload to API DTO for response
    return domain_to_dto_response(domain_result)

