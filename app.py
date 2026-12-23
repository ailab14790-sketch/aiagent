import os
from typing import Type

import streamlit as st
from crewai import Agent, Crew, LLM, Process, Task
from crewai.tools import BaseTool
from ddgs import DDGS
from pydantic import BaseModel, Field


# ---------- DuckDuckGo search tool ----------
class SearchInput(BaseModel):
    query: str = Field(..., description="What to search for on the web")


class DuckDuckGoSearchTool(BaseTool):
    name: str = "DuckDuckGo Search"
    description: str = "Search the web and return titles, links, and short descriptions."
    args_schema: Type[BaseModel] = SearchInput

    def _run(self, query: str) -> str:
        try:
            results = DDGS().text(query, max_results=6)
            if not results:
                return "No search results were found. Try another search query."

            items = []
            for number, result in enumerate(results, start=1):
                items.append(
                    f"{number}. {result.get('title', 'Untitled')}\n"
                    f"URL: {result.get('href', 'No URL')}\n"
                    f"Description: {result.get('body', 'No description')}"
                )
            return "\n\n".join(items)
        except Exception as error:
            return f"Search failed: {error}"


# ---------- Create the research report ----------
def get_api_key():
    try:
        return st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        return os.getenv("GEMINI_API_KEY", "")


def create_research_report(topic: str) -> str:
    api_key = get_api_key()
    if not api_key:
        raise ValueError("Add GEMINI_API_KEY in Streamlit Cloud → Settings → Secrets.")

    llm = LLM(
        model="gemini/gemini-2.5-flash",
        api_key=api_key,
        temperature=0.2,
    )

    researcher = Agent(
        role="AI Research Analyst",
        goal="Research the given topic and write a clear, balanced report.",
        backstory=(
            "You are a careful research analyst. You search the web, compare sources, "
            "explain difficult ideas simply, and never invent facts or references."
        ),
        tools=[DuckDuckGoSearchTool()],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    task = Task(
        description=(
            f"Research this topic: {topic}\n\n"
            "Search the web using several focused queries. Prefer reliable sources such as "
            "universities, official organizations, research institutions, and established "
            "publications. Compare information from multiple sources. Do not invent facts, "
            "statistics, or URLs. Include clickable links only to sources found through search.\n\n"
            "Write a beginner-friendly Markdown report with these headings:\n"
            "# Research Report: [Topic]\n"
            "## Executive Summary\n## Introduction\n## Key Findings\n"
            "## Detailed Analysis\n## Challenges and Limitations\n"
            "## Conclusion\n## References"
        ),
        expected_output="A well-organized research report with findings and clickable source links.",
        agent=researcher,
    )

    crew = Crew(
        agents=[researcher],
        tasks=[task],
        process=Process.sequential,
        verbose=True,
    )
    return str(crew.kickoff())


# ---------- Streamlit website ----------
st.set_page_config(page_title="AI Research Agent", page_icon="🔎", layout="wide")
st.title("🔎 AI Research Agent")
st.write("Enter a topic and let your AI agent research it and write a report.")
st.caption("Powered by CrewAI, Google Gemini, and DuckDuckGo search.")

with st.sidebar:
    st.header("About")
    st.write("This app uses one AI agent to search the web and prepare a research report.")
    st.markdown("[Get a Gemini API key](https://aistudio.google.com/apikey)")

topic = st.text_area(
    "What would you like to research?",
    placeholder="Example: How is artificial intelligence changing education?",
    height=120,
)

if st.button("Generate research report", type="primary"):
    if not topic.strip():
        st.warning("Please enter a research topic.")
    else:
        with st.spinner("The agent is searching and writing. This may take a few minutes..."):
            try:
                st.session_state.report = create_research_report(topic.strip())
                st.session_state.topic = topic.strip()
            except Exception as error:
                st.error(f"Could not create the report: {error}")

if st.session_state.get("report"):
    st.divider()
    st.subheader("Your research report")
    st.markdown(st.session_state.report)
    filename = "research_report.md"
    st.download_button(
        "Download report",
        data=st.session_state.report,
        file_name=filename,
        mime="text/markdown",
    )

st.caption("AI-generated reports can contain mistakes. Check important information against the sources.")
