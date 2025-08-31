from langchain.prompts import ChatPromptTemplate
from langgraph.func import task

from app.internal.domain.models import TextExtractionResult
from app.internal.config.model_config import model_config
from app.internal.workflows.utils import encode_pdf_to_base64

# Template prompt - replace with your specific extraction requirements
SYSTEM_TEMPLATE = """
You are a document processing assistant. Your task is to extract text content from documents.

Instructions:
1. Analyze the provided document
2. Extract the main text content
3. Provide a confidence score based on text clarity
4. Note any issues or suggestions for improvement

Return your response in the following JSON format:
{
    "text_content": "extracted text here",
    "extracted_data": {
        "word_count": number,
        "language": "detected language",
        "document_type": "detected document type"
    },
    "confidence_score": 0.0-1.0,
    "source_span": "location description",
    "suggestions": ["suggestion1", "suggestion2"],
    "status": "ok|needs_review|incomplete"
}

Focus on accuracy and provide helpful feedback for human reviewers.
"""

USER_TEMPLATE = "Extract and analyze the text content from this document."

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

# Create prompt template for text processing
prompt_template_text = ChatPromptTemplate.from_messages([
    ("system", "{system_prompt}"),
    ("human", "{user_template}\n\nDocument content:\n{content}")
])

@task
async def extract_text_from_pdf(path: str) -> TextExtractionResult:
    """Extract text content from PDF document."""
    model = model_config.get_chat_model()
    
    prompt_components = {
        "system_prompt": SYSTEM_TEMPLATE,
        "user_template": USER_TEMPLATE,
        "doc": encode_pdf_to_base64(path),
    }
    
    prompt = prompt_template_pdf.invoke(prompt_components)
    result: TextExtractionResult = await model.with_structured_output(TextExtractionResult).ainvoke(prompt)
    
    return result

@task
async def extract_text_from_content(content: str) -> TextExtractionResult:
    """Extract and analyze text content from raw text."""
    model = model_config.get_chat_model()
    
    prompt_components = {
        "system_prompt": SYSTEM_TEMPLATE,
        "user_template": USER_TEMPLATE,
        "content": content,
    }
    
    prompt = prompt_template_text.invoke(prompt_components)
    result: TextExtractionResult = await model.with_structured_output(TextExtractionResult).ainvoke(prompt)
    
    return result