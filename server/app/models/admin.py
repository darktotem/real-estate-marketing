from flask import Blueprint, request

import jwt
from extensions import db
from schemas.admin import (AdminSchema
admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.post('/login')
def login():
    data, er = load_json(request)