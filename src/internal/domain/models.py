from pydantic import BaseModel, Field
from typing import List, Literal, Dict, Any

class DocumentProcessingRequest(BaseModel):
    """Generic request model for document processing workflows."""
    thread_id: str
    document_paths: List[str] = Field(description="List of document file paths to process")
    processing_config: Dict[str, Any] = Field(
        default_factory=dict,
        description="Configuration parameters for document processing"
    )

class ExtractionResult(BaseModel):
    """Base model for extraction results with common fields."""
    extracted_data: Dict[str, Any] = Field(
        description="Dictionary containing extracted key-value pairs"
    )
    confidence_score: float = Field(
        ge=0.0, le=1.0, description="Overall confidence score for the extraction"
    )
    source_span: str = Field(
        description="Location where data was found (e.g., 'lines 2-4', 'page 1')"
    )
    suggestions: List[str] = Field(
        default_factory=list,
        description="Notes for human review or quality improvement"
    )
    status: Literal["ok", "needs_review", "incomplete"] = Field(
        description="Processing quality status"
    )

class TextExtractionResult(ExtractionResult):
    """Template model for text extraction results."""
    text_content: str = Field(description="Extracted text content")
    
class StructuredExtractionResult(ExtractionResult):
    """Template model for structured data extraction results."""
    structured_fields: Dict[str, str] = Field(
        description="Structured field names and values"
    )

class WorkflowResponse(BaseModel):
    """Generic response model for workflow execution."""
    results: Dict[str, Any] = Field(
        description="Dictionary containing processing results for each document/task"
    )
    workflow_status: Literal["completed", "partial", "failed"] = Field(
        description="Overall workflow execution status"
    )
    execution_time: float = Field(description="Time taken to execute workflow in seconds")
    thread_id: str = Field(description="Thread ID for workflow execution tracking")