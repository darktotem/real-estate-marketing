from marshmallow import Schema, fields, validate

from .common import Str, safe_link

TEXT = lambda n: Str(allow_none=False, validate=validate.Length(max=n))  # noqa: E731
URL = lambda: Str(validate=validate.Regexp(r"^(https?://.{3,290})?$", error="Must be a full https:// URL, or empty."))  # noqa: E731


class SettingsSchema(Schema):
    """Every field optional: PATCH only what changed. Unknown keys are rejected."""

    company_name = Str(validate=validate.Length(min=1, max=120))
    tagline = TEXT(200)
    phone = Str(validate=validate.Regexp(r"^(\+?[0-9 ()\-]{7,20})?$", error="Enter a valid phone number."))
    email = Str(validate=[validate.Length(max=255), validate.Regexp(r"^([^@\s]+@[^@\s]+\.[^@\s]+)?$", error="Enter a valid email address.")])
    address = TEXT(300)
    whatsapp_number = Str(validate=validate.Regexp(r"^(\d{8,15})?$", error="Digits only with country code, e.g. 254712345678."))
    whatsapp_template = TEXT(500)
    whatsapp_listing_template = TEXT(500)
    hero_title = TEXT(150)
    hero_subtitle = TEXT(300)
    about_text = TEXT(5000)
    footer_text = TEXT(300)
    facebook_url = URL()
    instagram_url = URL()
    x_url = URL()
    tiktok_url = URL()
    youtube_url = URL()


class HeroSlideSchema(Schema):
    title = Str(required=True, validate=validate.Length(min=1, max=120))
    subtitle = Str(allow_none=True, validate=validate.Length(max=300))
    cta_label = Str(allow_none=True, validate=validate.Length(max=40))
    cta_link = safe_link(allow_none=True)
    position = fields.Integer(validate=validate.Range(min=0, max=1000))
    is_active = fields.Boolean()
