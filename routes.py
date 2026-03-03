from flask import Blueprint, jsonify, request
from app.services import fetch_external_data, apply_business_logic
import time, asyncio

main = Blueprint('main', __name__)

@main.route('/health')
def health(): return jsonify({"status": "online"}), 200

@main.route('/summary')
def get_summary():
    cat = request.args.get('category')
    raw_data = asyncio.run(fetch_external_data())
    result = apply_business_logic(raw_data, cat).model_dump()
    return jsonify(result)
