from pydantic import BaseModel

class PaperStructure(BaseModel):
    title: str
    problem_statement: str
    research_gap: str
    dataset: str
    methodology: str
    evaluation_metrics: str
    key_results: str
    limitations: str
    contribution: str