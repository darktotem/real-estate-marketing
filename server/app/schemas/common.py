from marshmallow import fields, validate


class Str(fields.String):
    """String that trims surrounding whitespace before validation."""

    def _deserialize(self, value, attr, data, **kwargs):
        return super()._deserialize(value, attr, data, **kwargs).strip()


def safe_link(**kwargs):
    """Only relative paths, http(s), tel: and mailto: links. Blocks javascript: and friends."""
    return Str(
        validate=[
            validate.Length(max=300),
            validate.Regexp(r"^(/(?!/)|https?://|tel:|mailto:)", error="Must be a /path, https:// URL, tel: or mailto: link."),
        ],
        **kwargs,
    )
