from typing import List

from pydantic import BaseModel, Field


class Source(BaseModel):
    """Information Schema for a source used by the agent"""

    url: str = Field(description="The URL of the source")


class AgentResponse(BaseModel):
    """Response Schema for the agent response with answer and source"""

    answer: str = Field(description="The answer to the question")
    sources: List[Source] = Field(
        default_factory=list, description="List of sources used to generate the answer"
    )
