from typing import Literal

from pydantic import BaseModel


class TicketSubmissionResponse(BaseModel):
    status: Literal["received"]
    message: str
    ticket_id: int