from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url
from dotenv import load_dotenv

load_dotenv()

# Model setup
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

# Search Agent
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search]
    )

# Reader Agent
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url]
    )

# Writer Chain
writer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an expert research analyst and report writer.

Rules:
- Use only the provided research.
- Include facts, dates, statistics and trends whenever available.
- Do not invent information.
- Write professionally.
- Mention source references where possible.
- Include all URLs found in the research.
"""
    ),
    (
        "human",
        """Write a detailed research report.

Topic:
{topic}

Research Gathered:
{research}

Structure:

# Introduction

# Key Findings
(Minimum 5 detailed findings)

# Market/Data Insights
(Include numbers, statistics, dates and trends)

# Conclusion

# Sources
(List all URLs found in the research)

Make the report analytical, detailed and evidence-based.
"""
    ),
])

writer_chain = writer_prompt | llm | StrOutputParser()

# Critic Chain
critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a professional research evaluator.

Evaluate the report based on:
1. Structure
2. Accuracy
3. Evidence and Sources
4. Depth of Analysis
5. Readability

Give a fair score.
"""
    ),
    (
        "human",
        """Review the research report below.

Report:
{report}

Respond exactly in this format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
...
"""
    ),
])

critic_chain = critic_prompt | llm | StrOutputParser()


