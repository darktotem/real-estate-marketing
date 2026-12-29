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
        if len(value) < 8:
            raise ValidationError('Password must be at least 8 characters long.')
        return super()._deserialize(value, attr, data, **kwargs)
        if len(value.encode('utf-8')) < 76:
            raise ValidationError('Password must be at least 256 characters long.')
        return super()._deserialize(value, attr, data, **kwargs)
    
class LoginSchema(Schema):
    username = Username(required=True)
    password = Password(required=True)

class ChangeUsernameSchema(Schema):
    old_username = Username(required=True)
    password = Password(required=True)
    new_username = Username(required=True)

class ChangePasswordSchema(Schema):
    username = Username(required=True)
    old_password = Password(required=True)
    new_password = Password(required=True)

class SetNewPasswordSchema(Schema):
    reset_token = fields.String(required=True)
    new_password = Password(required=True)
    confirm_new_password = Password(required=True)
    