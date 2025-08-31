from langchain.prompts import ChatPromptTemplate
from langgraph.func import task

from app.internal.domain.models import StructuredExtractionResult
from app.internal.config.model_config import model_config
from app.internal.workflows.utils import encode_pdf_to_base64

# Template prompt for structured data extraction
SYSTEM_TEMPLATE = """
You are a structured data extraction assistant. Your task is to extract specific structured information from documents.

Instructions:
1. Analyze the provided document for structured data
2. Extract key-value pairs based on the document type
3. Provide confidence scores for your extractions
4. Note any issues or uncertainties

Return your response in the following JSON format:
{
    "structured_fields": {
        "field_name_1": "extracted_value_1",
        "field_name_2": "extracted_value_2"
    },
    "extracted_data": {
        "document_type": "detected document type",
        "extraction_method": "method used",
        "fields_found": ["list", "of", "fields"]
    },
    "confidence_score": 0.0-1.0,
    "source_span": "location where data was found",
    "suggestions": ["suggestion1", "suggestion2"],
    "status": "ok|needs_review|incomplete"
}

Common document types to recognize:
- Forms: Look for labeled fields and their values
- Tables: Extract row/column data
- Invoices: Extract amounts, dates, vendor info
- Identity documents: Extract personal information
- Contracts: Extract key terms and parties

Adapt your extraction based on the document type you detect.
"""

USER_TEMPLATE = "Extract structured data from this document. Focus on key-value pairs and organized information."

# Create prompt template for PDF processing
prompt_template_pdf = ChatPromptTemplate.from_messages([
    ("system", "{system_prompt}"),
    ("human", [
        {
            "type": "text",
            "text": "{user_template}"
        },
        {
            "type": "file",
            "source_type": "base64",
            "data": "{doc}",
            "mime_type": "application/pdf",
        }
    ])
])

@task
async def extract_structured_data(path: str) -> StructuredExtractionResult:
    """Extract structured data from document."""
    model = model_config.get_chat_model()
    
    prompt_components = {
        "system_prompt": SYSTEM_TEMPLATE,
        "user_template": USER_TEMPLATE,
        "doc": encode_pdf_to_base64(path),
    }
    
    prompt = prompt_template_pdf.invoke(prompt_components)
    result: StructuredExtractionResult = await model.with_structured_output(StructuredExtractionResult).ainvoke(prompt)
    
    return result