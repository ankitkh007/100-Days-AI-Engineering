import os  # noqa: I001
import logging

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

from langchain_core.exceptions import (
    ModelRateLimitError,
    ModelTimeoutError,
    ModelConnectionError,
    ModelAPIError
)

load_dotenv()

logging.basicConfig(level=logging.INFO)

retryable_errors = (
    ModelRateLimitError,
    ModelTimeoutError,
    ModelConnectionError,
    ModelAPIError
)

# Primary model
primary_model = ChatGoogleGenerativeAI(
    model=os.environ["GEMINI_MODEL"],
    timeout=10,
    max_retries=1
)

# Backup model
backup_model = ChatGoogleGenerativeAI(
    model=os.environ["BACKUP_GEMINI_MODEL"],
    timeout=10,
    max_retries=1
)

# Configure retries
retry_model = primary_model.with_retry(
    retry_if_exception_type=retryable_errors,
    stop_after_attempt=3,
    wait_exponential_jitter=True
)

# Configure fallback
reliable_model = retry_model.with_fallbacks(
    [backup_model],
    exceptions_to_handle=retryable_errors
)

# Create prompt
prompt = PromptTemplate.from_template(
    "Explain {topic} in simple English."
)

# Build chain
chain = prompt | reliable_model | StrOutputParser()

# User input
topic = input("Enter a topic: ")

try:
    result = chain.invoke({
        "topic": topic
    })

    print(result)

except Exception as error:  # noqa: BLE001
    logging.error("Request failed: %s", type(error).__name__)  # noqa: LOG015

    print(
        "Unable to generate a response. "
        "Please try again later."
    )