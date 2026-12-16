from pydantic import BaseModel, HttpUrl


class Job(BaseModel):
    id: str
    title: str
    company: str
    location: str | None = None
    url: HttpUrl
    description: str | None = None
    source: str


class SearchResponse(BaseModel):
    query: str
    count: int
    jobs: list[Job]


class HealthResponse(BaseModel):
    status: str
