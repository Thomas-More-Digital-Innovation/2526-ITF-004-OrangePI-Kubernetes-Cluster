from flask import Blueprint, request, jsonify
from app import db
from app.models import Entry
from sqlalchemy import select

main = Blueprint('main', __name__)

# GET all entries
@main.route('/entries', methods=['GET'])
def get_entries():
    entries = db.session.execute(select(Entry)).scalars().all()
    return jsonify([{
        'id': entry.id,
        'title': entry.title,
        'description': entry.description,
        'status': entry.status
    } for entry in entries]), 200


# GET single entry
@main.route('/entries/<int:id>', methods=['GET'])
def get_entry(id):
    entry = db.session.get(Entry, id)
    if not entry:
        return jsonify({'error': 'Entry not found'}), 404
    
    return jsonify({
        'id': entry.id,
        'title': entry.title,
        'description': entry.description,
        'status': entry.status
    }), 200


# POST create new entry
@main.route('/entries', methods=['POST'])
def create_entry():
    data = request.get_json()
    
    if not data or not data.get('title') or not data.get('description'):
        return jsonify({'error': 'Title and description are required'}), 400
    
    entry = Entry(
        title=data.get('title'),
        description=data.get('description'),
        status=data.get('status', False)
    )
    db.session.add(entry)
    db.session.commit()
    
    return jsonify({
        'id': entry.id,
        'title': entry.title,
        'description': entry.description,
        'status': entry.status
    }), 201


# PUT update entry
@main.route('/entries/<int:id>', methods=['PUT'])
def update_entry(id):
    entry = db.session.get(Entry, id)
    if not entry:
        return jsonify({'error': 'Entry not found'}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    if 'title' in data:
        entry.title = data['title']
    if 'description' in data:
        entry.description = data['description']
    if 'status' in data:
        entry.status = data['status']
    
    db.session.commit()
    
    return jsonify({
        'id': entry.id,
        'title': entry.title,
        'description': entry.description,
        'status': entry.status
    }), 200


# PATCH toggle status
@main.route('/entries/<int:id>/toggle', methods=['PATCH'])
def toggle_entry(id):
    entry = db.session.get(Entry, id)
    if not entry:
        return jsonify({'error': 'Entry not found'}), 404
    
    entry.status = not entry.status
    db.session.commit()
    
    return jsonify({
        'id': entry.id,
        'title': entry.title,
        'description': entry.description,
        'status': entry.status
    }), 200


# DELETE entry
@main.route('/entries/<int:id>', methods=['DELETE'])
def delete_entry(id):
    entry = db.session.get(Entry, id)
    if not entry:
        return jsonify({'error': 'Entry not found'}), 404
    
    db.session.delete(entry)
    db.session.commit()
    
    return jsonify({'message': 'Entry deleted successfully'}), 200


# Root endpoint
@main.route('/')
def index():
    return jsonify({
        'message': 'Flask CRUD API',
        'endpoints': {
            'GET /entries': 'Get all entries',
            'GET /entries/<id>': 'Get single entry',
            'POST /entries': 'Create new entry',
            'PUT /entries/<id>': 'Update entry',
            'PATCH /entries/<id>/toggle': 'Toggle entry status',
            'DELETE /entries/<id>': 'Delete entry'
        }
    }), 200


# Error handlers moved to app directly in factory or registered here
@main.app_errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Not found'}), 404


@main.app_errorhandler(500)
def internal_error(e):
    return jsonify({'error': 'Internal server error'}), 500

