from dotenv import load_dotenv

load_dotenv()
from langchain.agents import tool
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda



@tool
def get_text_length(text: str) -> int:
    """Returns the length of the text by characters"""
    text = text.strip("'\n").strip('"') # strip away non alphabetic characters
    return len(text)

def main():
    print("Hello from langchain-course!")
    print(get_text_length("Hello, world!"))

if __name__ == "__main__":
    main()
