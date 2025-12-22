from pydantic import BaseModel
from datetime import datetime

class Student(BaseModel):
    id: str
    createdAt: datetime
    name: str
    country: str
    state: str
    city: str
    country_code: str
    credit_card_balance: str
    dob: datetime
    issurer: str
    job_title: str
    job_type: str
    joining_date: datetime