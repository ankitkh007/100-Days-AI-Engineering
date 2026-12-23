import os

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL")
)

parser = StrOutputParser()

# classification prompt jisse classify hoga question
classification_prompt = PromptTemplate.from_template(
    """
    Classify the following question into one category:

    DSA, Backend, AI/ML, General

    Return only the category name.

    Question: {question}
    """
)

classification_chain = (
    classification_prompt | model | parser
)


category = classification_chain.invoke({"question": "Explain Spring Security."})

#print(category)

# specialized prompts
dsa_prompt = PromptTemplate.from_template(
    """
    You are an experienced dsa programming teacher.

    Explain the question with Python code
    and a step-by-step dry run.

    Question: {question}
    """
)

backend_prompt = PromptTemplate.from_template(
    """
    You are an experienced backend teacher.

    Answer in this question in simple english terms with real world example.

    Question: {question}
    """
)

aiml_prompt = PromptTemplate.from_template(
    """
    You are an experienced AI/ML teacher.

    Answer in this question in simple english terms with real world example.

    Question: {question}
    """
)

general_prompt = PromptTemplate.from_template(
    """
    You are a helpful assistant.

    Explain the following question in simple English.

    Question: {question}
    """
)


# separate chains

dsa_chain = (dsa_prompt | model | parser)
backend_chain = (backend_prompt | model | parser)
aiml_chain = (aiml_prompt | model | parser)
general_chain = (general_prompt | model | parser)

# routing logic
while True:

    question = input("Ask a question: ")

    if question == "exit":
        break

    data = {"question": question}

    category = classification_chain.invoke(data)

    category = category.strip().lower()

    if category == "dsa":

        result = dsa_chain.invoke(data)

    elif category == "backend":

        result = backend_chain.invoke(data)

    elif category == "ai/ml":

        result = aiml_chain.invoke(data)

    else:

        result = general_chain.invoke(data)

    print("Category:", category)
    print(result)
