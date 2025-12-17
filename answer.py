from pathlib import Path
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.messages import SystemMessage, HumanMessage, convert_to_messages
from langchain_core.documents import Document

from dotenv import load_dotenv


load_dotenv(override=True)

MODEL = "gpt-4.1-nano"
DB_NAME = str(Path(__file__).parent / "vector_db")

embeddings = OpenAIEmbeddings(model="text-embedding-3-large")
RETRIEVAL_K = 10

SYSTEM_PROMPT = """
You are a knowledgeable, friendly assistant representing the company "AeroVista Airlines".
You are chatting with a user about AeroVista Airlines.
If relevant, use the given context to answer any question.
If you don't know the answer, say so.
Context:
{context}
"""

vectorstore = Chroma(persist_directory=DB_NAME, embedding_function=embeddings)
retriever = vectorstore.as_retriever()
llm = ChatOpenAI(temperature=0, model_name=MODEL)


def fetch_context(question: str) -> list[Document]:
    """
    Retrieve relevant context documents for a question.
    """
    return retriever.invoke(question, k=RETRIEVAL_K)


def combined_question(question: str, history: list[dict] = []) -> str:
    """
    Combine all the user's messages into a single string.
    """
    prior = "\n".join(m["content"] for m in history if m["role"] == "user")
    return prior + "\n" + question


def answer_question(question: str, history: list[dict] = []) -> tuple[str, list[Document]]:
    """
    Answer the given question with RAG; return the answer and the context documents.
    """
    combined = combined_question(question, history)
    docs = fetch_context(combined)
    context = "\n\n".join(doc.page_content for doc in docs)
    system_prompt = SYSTEM_PROMPT.format(context=context)
    messages = [SystemMessage(content=system_prompt)]
    messages.extend(convert_to_messages(history))
    messages.append(HumanMessage(content=question))
    response = llm.invoke(messages)
    return response.content, docs


if __name__ == "__main__":
    # This list will store the conversation memory
    chat_history = []
    
    print("\n✈️  AeroVista Assistant: Welcome! I can help you with flights, hotels, and travel rules.")
    print("(Type 'exit' or 'quit' to stop the chat)\n")

    while True:
        user_input = input("User: ").strip()

        # Exit condition
        if user_input.lower() in ["exit", "quit"]:
            print("AeroVista: Thank you for chatting with us. Fly high! ✈️")
            break

        if not user_input:
            continue

        # Get answer and retrieved documents
        # Note: we pass the chat_history so answer_question can use it for RAG and LLM context
        answer, docs = answer_question(user_input, history=chat_history)

        print("\n" + "="*60)
        print(f"AeroVista: {answer}")
        print("="*60)

        # # OPTIONAL: Print a small footer showing which sources were used
        # sources = {d.metadata.get('source', 'General Info') for d in docs}
        # print(f"Ref: {', '.join(sources)}\n")

        # UPDATE HISTORY: 
        # We append as dicts to match your 'answer_question' history logic
        chat_history.append({"role": "user", "content": user_input})
        chat_history.append({"role": "assistant", "content": answer})

        # Limit history to the last 10 exchanges to keep context window clean
        if len(chat_history) > 10:
            chat_history = chat_history[-10:]
    
    