
from pydantic import BaseModel, Field


class StudyPlan(BaseModel):
    subject: str = Field(
        description="Subject the student wants to study"
    )

    hours_per_day: float = Field(
        description="Number of hours to study each day"
    )

    days: int = Field(
        description="Number of study days"
    )

    total_hours: float = Field(
        description="Total study hours"
    )

    recommendation: str = Field(
        description="A short study recommendation"
    )
