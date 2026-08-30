from __future__ import annotations
import uuid 
from datetime import date,datetime,timedelta,timezone
from typing import Literal 

from pydantic import BaseModel, Field 

CommitmentKind = Literal[
    "renewal",
    "warranty",
    "trial_conversion",
    "document_expiry",
    "premium_due",
    "other",
]

Status = Literal["open","surfaced","closed"]

class Commitment(BaseModel):

    counterparty:str = Field(description="Who the commitment is with, e.g. 'HDFC Ergo")
    kind: CommitmentKind
    summary: str = Field(description="One plain sentence a non-lawyer understands")
    source_quote: str = Field(description="Verbatim text from the document that supports this commitment")
    trigger_date : date = Field(description="The date the consequence lands")
    notice_days: int | None = Field(
        default=None,
        description="Act this many days before trigger_date. None means act on the day.",
    )

    confidence: float = Field(ge=0.0, le=1.0)
    provenance: Literal["untrusted"] = "untrusted"

    @property
    def action_date(self) -> date:
        """When the human actually needs to do something."""
        return self.trigger_date - timedelta(days=self.notice_days or 0)
    

class ExtractionResult(BaseModel):
    """What the extractor returns for one document."""
 
    document_type: str = Field(description="e.g. 'two-wheeler insurance policy'")
    commitments: list[Commitment]
    unclear: list[str] = Field(
        default_factory=list,
        description="Things that look like commitments but couldn't be pinned to a "
        "date, phrased as questions for the human. These go in the confirmation "
        "reply — surfacing uncertainty at intake is how the system stays trustworthy.",
    )
 
 
class StoredCommitment(BaseModel):
    """A Commitment plus our bookkeeping. This is what lives in the database."""
 
    id: str = Field(default_factory=lambda: uuid.uuid4().hex[:12])
    owner: str = Field(description="Who this belongs to — an email address")
    source_document: str = Field(description="Filename or message id it came from")
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    status: Status = "open"
    commitment: Commitment
 
    @property
    def action_date(self) -> date:
        return self.commitment.action_date
 
    def is_due(self, today: date, horizon_days: int) -> bool:
        return self.status == "open" and self.action_date <= today + timedelta(days=horizon_days)
