from langchain_openai import ChatOpenAI
from langchain_experimental.agents import create_pandas_dataframe_agent

def create_agent(df):

    llm = ChatOpenAI(
        temperature=0,
        model="gpt-4"
    )

    agent = create_pandas_dataframe_agent(llm, df, verbose=True)

    return agent