from fastapi import APIRouter

from app.schemas.response import TicketSubmissionResponse
from app.schemas.ticket import TicketRequest

router = APIRouter()

@router.post(
    "/tickets",
    response_model= TicketSubmissionResponse,
    status_code=200,
)
def submit_ticket(ticket: TicketRequest) -> TicketSubmissionResponse:
    return TicketSubmissionResponse(
        status = "recieved",
        message="Ticket recieved successfully",
        
    ),