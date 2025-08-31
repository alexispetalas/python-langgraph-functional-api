import time
from typing import Dict, Any

from app.internal.domain.models import DocumentProcessingRequest, WorkflowResponse
from app.internal.workflows.document_processing.tasks import text_extraction, structured_extraction
from langgraph.checkpoint.memory import MemorySaver
from langgraph.func import entrypoint

# Create a checkpointer for persistence
checkpointer = MemorySaver()

@entrypoint(checkpointer=checkpointer)
async def process_documents(request: DocumentProcessingRequest) -> WorkflowResponse:
    """
    Generic document processing workflow.
    
    This is a template workflow that can be customized for specific use cases.
    Current implementation demonstrates both text and structured extraction.
    """
    start_time = time.time()
    results = {}
    
    try:
        # Process each document in the request
        for i, doc_path in enumerate(request.document_paths):
            document_results = {}
            
            # Extract text content
            if request.processing_config.get("extract_text", True):
                text_result = await text_extraction.extract_text_from_pdf(doc_path)
                document_results["text_extraction"] = text_result
            
            # Extract structured data
            if request.processing_config.get("extract_structured", True):
                structured_result = await structured_extraction.extract_structured_data(doc_path)
                document_results["structured_extraction"] = structured_result
            
            results[f"document_{i}"] = document_results
        
        execution_time = time.time() - start_time
        
        # Determine overall workflow status
        workflow_status = "completed"
        for doc_results in results.values():
            for extraction_result in doc_results.values():
                if extraction_result.status == "incomplete":
                    workflow_status = "partial"
                    break
        
        return WorkflowResponse(
            results=results,
            workflow_status=workflow_status,
            execution_time=execution_time,
            thread_id=request.thread_id
        )
        
    except Exception as e:
        execution_time = time.time() - start_time
        return WorkflowResponse(
            results={"error": str(e)},
            workflow_status="failed",
            execution_time=execution_time,
            thread_id=request.thread_id
        )