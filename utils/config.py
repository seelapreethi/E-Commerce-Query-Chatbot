import os

LANGSMITH_ENABLED = bool(
    os.getenv("LANGSMITH_API_KEY")
)

ENVIRONMENT = "development"

PROJECT_NAME = "ecommerce-chatbot"