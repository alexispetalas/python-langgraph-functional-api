"""Mappers for converting between API DTOs and Domain models."""

from app.api.v1.payloads.dto import (
    DocumentProcessingRequestDTO,
    WorkflowResponseDTO,
    ExtractionResultDTO,
    TextExtractionResultDTO,
    StructuredExtractionResultDTO
)
from app.internal.domain.models import (
    DocumentProcessingRequest,
    WorkflowResponse,
    ExtractionResult,
    TextExtractionResult,
    StructuredExtractionResult
)
from typing import Dict, Any

def dto_to_domain_request(dto: DocumentProcessingRequestDTO) -> DocumentProcessingRequest:
    """Convert API DTO to domain payload for requests."""
    return DocumentProcessingRequest(
        thread_id=dto.thread_id,
        document_paths=dto.document_paths,
        processing_config=dto.processing_config
    )

def domain_to_dto_response(domain: WorkflowResponse) -> WorkflowResponseDTO:
    """Convert domain payload to API DTO for responses."""
    return WorkflowResponseDTO(
        results=_convert_results_to_dto(domain.results),
        workflow_status=domain.workflow_status,
        execution_time=domain.execution_time,
        thread_id=domain.thread_id
    )

def _convert_results_to_dto(results: Dict[str, Any]) -> Dict[str, Any]:
    """Convert nested results from domain to DTO format."""
    converted_results = {}
    
    for key, value in results.items():
        if isinstance(value, dict):
            # Handle nested document results
            converted_value = {}
            for nested_key, nested_value in value.items():
                if isinstance(nested_value, TextExtractionResult):
                    converted_value[nested_key] = _text_extraction_to_dto(nested_value)
                elif isinstance(nested_value, StructuredExtractionResult):
                    converted_value[nested_key] = _structured_extraction_to_dto(nested_value)
                else:
                    converted_value[nested_key] = nested_value
            converted_results[key] = converted_value
        else:
            converted_results[key] = value
    
    return converted_results

def _text_extraction_to_dto(domain: TextExtractionResult) -> TextExtractionResultDTO:
    """Convert TextExtractionResult domain payload to DTO."""
    return TextExtractionResultDTO(
        extracted_data=domain.extracted_data,
        confidence_score=domain.confidence_score,
        source_span=domain.source_span,
        suggestions=domain.suggestions,
        status=domain.status,
        text_content=domain.text_content
    )

def _structured_extraction_to_dto(domain: StructuredExtractionResult) -> StructuredExtractionResultDTO:
    """Convert StructuredExtractionResult domain payload to DTO."""
    return StructuredExtractionResultDTO(
        extracted_data=domain.extracted_data,
        confidence_score=domain.confidence_score,
        source_span=domain.source_span,
        suggestions=domain.suggestions,
        status=domain.status,
        structured_fields=domain.structured_fields
    )