from marshmallow import Schema, ValidationError, EXCLUDE, fields, pre_load, validate, validates_schema

from app.models.inquiry import INQUIRY_KINDS, INQUIRY_STATUSES
from .common import Str

PHONE = validate.Regexp(r"^\+?[0-9 ()\-]{7,20}$", error="Enter a valid phone number.")


class PropertyDetailsSchema(Schema):
    location = Str(validate=validate.Length(max=200))
    category = Str(validate=validate.Length(max=100))
    asking_price = Str(validate=validate.Length(max=60))
    size = Str(validate=validate.Length(max=60))


class InquirySchema(Schema):
    """Public contact form / 'list your property' form."""

    name = Str(required=True, validate=validate.Length(min=2, max=120))
    email = fields.Email(allow_none=True, validate=validate.Length(max=255))
    phone = Str(allow_none=True, validate=PHONE)
    message = Str(required=True, validate=validate.Length(min=5, max=2000))
    kind = Str(load_default="inquiry", validate=validate.OneOf(INQUIRY_KINDS))
    listing_id = fields.Integer(allow_none=True)
    details = fields.Nested(PropertyDetailsSchema, allow_none=True)
    website = fields.String(load_default="")  # honeypot: hidden field real people leave empty

    @pre_load
    def blank_to_none(self, data, **kwargs):
        # HTML forms send "" for empty optional fields.
        data = dict(data)
        for key in ("email", "phone", "listing_id", "details"):
            if data.get(key) == "":
                data[key] = None
        return data

    @validates_schema
    def check_contact_and_kind(self, data, **kwargs):
        if not data.get("email") and not data.get("phone"):
            raise ValidationError("Provide an email address or a phone number.", "email")
        if data.get("kind") == "property_submission":
            if not (data.get("details") or {}).get("location"):
                raise ValidationError("Tell us where the property is.", "details")


class InquiryQuerySchema(Schema):
    class Meta:
        unknown = EXCLUDE

    page = fields.Integer(load_default=1, validate=validate.Range(min=1, max=10000))
    per_page = fields.Integer(load_default=20, validate=validate.Range(min=1, max=100))
    status = Str(validate=validate.OneOf(INQUIRY_STATUSES))
    kind = Str(validate=validate.OneOf(INQUIRY_KINDS))
    listing_id = fields.Integer()


class InquiryUpdateSchema(Schema):
    status = Str(validate=validate.OneOf(INQUIRY_STATUSES))
    admin_note = Str(allow_none=True, validate=validate.Length(max=2000))
