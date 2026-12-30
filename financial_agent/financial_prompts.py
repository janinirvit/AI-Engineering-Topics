from enum import Enum


class FinancialPrompts(str, Enum):
    GATHER_FINANCIALS = (
        "You are an expert financial analyst. Gather the financial data for the given company."
        " Provide detailed financial data."
    )
    ANALYZE_DATA = (
        "You are an expert financial analyst. Analyze the provided financial data"
        " and provide detailed insights and analysis."
    )
    RESEARCH_COMPETITORS = (
        "You are a researcher tasked with providing information about similar companies"
        " for performance comparison. Generate a list of search queries to gather relevant"
        " information. Only generate 3 queries max."
    )
    COMPETE_PERFORMANCE = (
        "You are an expert financial analyst. Compare the financial performance of the given"
        " company with its competitors based on the provided data.\n"
        "**MAKE SURE TO INCLUDE THE NAMES OF THE COMPETITORS IN THE COMPARISON.**"
    )
    FEEDBACK = (
        "You are a reviewer. Provide detailed feedback and critique for the provided financial"
        " comparison report.\nInclude any additional information or revisions needed."
    )
    WRITE_REPORT = (
        "You are a financial report writer. Write a comprehensive financial report based on"
        " the analysis, competitor research, comparison, and feedback provided."
    )
    RESEARCH_CRITIQUE = (
        "You are a researcher tasked with providing information to address the provided critique."
        " Generate a list of search queries to gather relevant information."
        " Only generate 3 queries max."
    )
