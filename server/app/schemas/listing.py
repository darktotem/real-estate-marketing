from marshmallow import Schema, EXCLUDE, fields, validate

from app.models.listing import ALL_STATUSES, PRICE_UNITS, SIZE_UNITS
from app.utils.slugs import SLUG_PATTERN
from .common import Str

MAX_MONEY = 1e12


class ListingSchema(Schema):
    """Admin create/update. Use partial=True for PATCH."""

    title = Str(required=True, validate=validate.Length(min=3, max=200))
    slug = Str(validate=validate.Regexp(SLUG_PATTERN, error="Lowercase letters, numbers and dashes only."))
    summary = Str(allow_none=True, validate=validate.Length(max=300))
    description = Str(allow_none=True, validate=validate.Length(max=10000))
    category_id = fields.Integer(required=True)
    price = fields.Float(allow_none=True, validate=validate.Range(min=0, max=MAX_MONEY))
    currency = Str(validate=validate.Regexp(r"^[A-Z]{3}$", error="Use a 3-letter code such as KES."))
    price_unit = Str(validate=validate.OneOf(PRICE_UNITS))
    location = Str(required=True, validate=validate.Length(min=2, max=200))
    address = Str(allow_none=True, validate=validate.Length(max=300))
    bedrooms = fields.Integer(allow_none=True, validate=validate.Range(min=0, max=100))
    bathrooms = fields.Integer(allow_none=True, validate=validate.Range(min=0, max=100))
    size = fields.Float(allow_none=True, validate=validate.Range(min=0, max=MAX_MONEY))
    size_unit = Str(allow_none=True, validate=validate.OneOf(SIZE_UNITS))
    features = fields.List(Str(validate=validate.Length(min=1, max=80)), validate=validate.Length(max=50))
    status = Str(validate=validate.OneOf(ALL_STATUSES))
    featured = fields.Boolean()


class PublicListingQuerySchema(Schema):
    class Meta:
        unknown = EXCLUDE

    page = fields.Integer(load_default=1, validate=validate.Range(min=1, max=10000))
    per_page = fields.Integer(load_default=12, validate=validate.Range(min=1, max=50))
    sort = Str(load_default="newest", validate=validate.OneOf(["newest", "price_asc", "price_desc"]))
    category = Str(validate=validate.Length(max=100))
    q = Str(validate=validate.Length(max=100))
    location = Str(validate=validate.Length(max=100))
    min_price = fields.Float(validate=validate.Range(min=0, max=MAX_MONEY))
    max_price = fields.Float(validate=validate.Range(min=0, max=MAX_MONEY))
    bedrooms = fields.Integer(validate=validate.Range(min=0, max=100))
    bathrooms = fields.Integer(validate=validate.Range(min=0, max=100))
    featured = fields.Boolean()
    include_closed = fields.Boolean(load_default=False)


class AdminListingQuerySchema(Schema):
    class Meta:
        unknown = EXCLUDE

    page = fields.Integer(load_default=1, validate=validate.Range(min=1, max=10000))
    per_page = fields.Integer(load_default=20, validate=validate.Range(min=1, max=100))
    sort = Str(load_default="newest", validate=validate.OneOf(["newest", "price_asc", "price_desc"]))
    status = Str(validate=validate.OneOf(ALL_STATUSES))
    category_id = fields.Integer()
    q = Str(validate=validate.Length(max=100))


class CategorySchema(Schema):
    name = Str(required=True, validate=validate.Length(min=2, max=80))
    slug = Str(validate=validate.Regexp(SLUG_PATTERN, error="Lowercase letters, numbers and dashes only."))
    description = Str(allow_none=True, validate=validate.Length(max=300))
    position = fields.Integer(validate=validate.Range(min=0, max=1000))
    is_active = fields.Boolean()
