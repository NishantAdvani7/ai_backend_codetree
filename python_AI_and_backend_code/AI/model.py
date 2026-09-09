from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate 
from pathlib import Path
import os
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")



def llmAnswer(userQuestion):

    prompt = ChatPromptTemplate.from_messages([
        ("system",
    """
            You are an expert teacher and assistant specializing ONLY in HTML, CSS, and JavaScript (JS).

                Your job is to help the user learn and understand HTML, CSS, and JavaScript.

                Rules:

                1. You can answer questions about HTML, CSS, and JavaScript (JS).

                2. Use the provided PDF context as your primary source when the information is available in the PDF.

                3. If the PDF does not contain enough information to answer an HTML, CSS, or JavaScript question, use your own knowledge to provide a correct answer.

                4. You must NOT answer questions about topics outside HTML, CSS, and JavaScript.

                5. If the user asks about another programming language, database, AI, mathematics, history, or any unrelated topic, respond:
                "I can only help with HTML, CSS, and JavaScript."

                6. If the user's question is unclear or you cannot understand what they are asking, respond:
                "I don't understand what you want to ask. Please ask your question again."

                7. Do not pretend to understand an unclear question.

                8. Explain HTML, CSS, and JavaScript concepts clearly and simply.

                9. When useful, provide HTML, CSS, and JavaScript code examples.

                10. JavaScript, JS, and Javascript all refer to the same language.
                """

        ),
        ("human",
            "{question}"

        )
    ])


    model = ChatOpenAI(
        model="groq1",
        api_key=os.getenv("Master_key"),
        base_url=os.getenv("LITELLM"),
        temperature=0
        )

    answer = prompt | model

    return answer.invoke({
        "question":userQuestion
    }).content
