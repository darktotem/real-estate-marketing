import re
from marshmallow import fields, ValidationError, Schema 

class Username(fields.String):
    def _deserialize(self, value, attr, data, **kwargs):
        if not Username.match(r'^[a-zA-Z0-9_.]+$', value):
            raise ValidationError('Username must contain only letters, numbers, and underscores.')
        return super()._deserialize(value, attr, data, **kwargs)

class Name(fields.String):
    def _deserialize(self, value, attr, data, **kwargs):
        if not Name.match(r'^[a-zA-Z\s]+$', value):
            raise ValidationError('Name must contain only letters and spaces.')
        return super()._deserialize(value, attr, data, **kwargs)


class Password(fields.String):
    def _deserialize(self, value, attr, data, **kwargs):
        value = super()._deserialize(value, attr, data, **kwargs)
        if len(value) < 8:
            raise ValidationError("Must be at least 8 characters")
        if len(value.encode("utf-8")) > 72:
            raise ValidationError("Must be at most 72 bytes (bcrypt limit)")
        return value
    
    def _validate_new_password(self, value):
        if len(value) < 10:
            raise ValidationError("Must be at least 10 characters")
        if len(value.encode("utf-8")) > 72:
            raise ValidationError("Must be at most 72 bytes (bcrypt limit)")

    
class LoginSchema(Schema):
    username = Username(required=True)
    password = Password(required=True)

class ChangeUsernameSchema(Schema):
    old_username = Username(required=True)
    password = Password(required=True)
    new_username = Username(required=True)

class ChangeEmailSchema(Schema):
    username = Username(required=True)
    password = Password(required=True)
    new_email = fields.Email(required=True)

class ChangePasswordSchema(Schema):
    username = Username(required=True)
    old_password = Password(required=True)
    new_password = Password(required=True)

class SetNewPasswordSchema(Schema):
    reset_token = fields.String(required=True)
    new_password = Password(required=True)
    confirm_new_password = Password(required=True)

#  output schema

class UserSchema(Schema):
    """Output only. password_hash and recovery fields are never listed, so they can't leak."""
    id = fields.Int(dump_only=True)
    name = fields.String(dump_only=True)
    username = fields.String(dump_only=True)
    email = fields.String(dump_only=True, allow_none=True)
    is_active = fields.Boolean(dump_only=True)
    must_change_password = fields.Boolean(dump_only=True)
    created_at = fields.DateTime(dump_only=True)


user_schema = UserSchema()
users_schema = UserSchema(many=True)