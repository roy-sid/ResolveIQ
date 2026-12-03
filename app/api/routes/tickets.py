from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.ticket import Ticket
from app.schemas.response import TicketSubmissionResponse
from app.schemas.ticket import TicketRequest

router = APIRouter()


@router.post(
    "/tickets",
    response_model=TicketSubmissionResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Tickets"],
)
def submit_ticket(
    ticket: TicketRequest,
    db: Session = Depends(get_db),
) -> TicketSubmissionResponse:

    db_ticket = Ticket(**ticket.model_dump())

    try:
        db.add(db_ticket)
        db.commit()
        db.refresh(db_ticket)

    except Exception:
        db.rollback()
        raise

    return TicketSubmissionResponse(
        status="received",
        message="Ticket received successfully",
        ticket_id=db_ticket.id,
    )