from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.database import get_session
from app.repositories.conversation import ConversationRepository
from app.services.conversation import ConversationService

SessionDep = Annotated[Session, Depends(get_session)]

def get_conversation_service(session: SessionDep) -> "ConversationService":
    return ConversationService(ConversationRepository(session))

ConversationServiceDep = Annotated[ConversationService, Depends(get_conversation_service)]