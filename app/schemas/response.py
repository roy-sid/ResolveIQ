from typing import Literal
from pydantic import BaseModel

class TicketSubmissionResponse(BaseModel):
    status: Literal["recieved"]

    message: str
    