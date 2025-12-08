from fastapi import APIRouter, Depends, Form, Request, status
from fastapi.responses import RedirectResponse
from pydantic import EmailStr
from sqlalchemy.orm import Session

from app import models
from app.deps import get_db

router = APIRouter(tags=["forms"])


@router.post("/contact-us", status_code=status.HTTP_303_SEE_OTHER, name="submit-contact")
async def submit_contact(
    request: Request,
    name: str = Form(...),
    country: str = Form(""),
    phone: str = Form(""),
    email: EmailStr | None = Form(None),
    interested_products: str = Form(""),
    message: str = Form(""),
    enquiry_type: models.EnquiryType = Form(models.EnquiryType.CONTACT),
    db: Session = Depends(get_db),
):
    """
    Persist a contact/quote enquiry and bounce back to the contact page with feedback.
    """
    enquiry = models.Enquiry(
        name=name.strip(),
        country=country.strip(),
        phone=phone.strip(),
        email=str(email) if email else None,
        interested_products=interested_products.strip(),
        message=message.strip(),
        enquiry_type=enquiry_type,
        status=models.EnquiryStatus.NEW,
    )

    db.add(enquiry)
    db.commit()

    # Redirect with a short success flag the template can read
    redirect_url = request.url_for("contact")
    return RedirectResponse(
        url=f"{redirect_url}?submitted=true",
        status_code=status.HTTP_303_SEE_OTHER,
    )
