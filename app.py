from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# SQLite database configuration
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(basedir, "userdata.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

from models import db, User, Parent, Child, UserType
db.init_app(app)

from sqlalchemy.exc import IntegrityError

# Parent routes
@app.route('/api/parents', methods=['GET'])
def get_all_parents():
    parents = Parent.query.all()
    return jsonify([{
        'id': p.id,
        'first_name': p.user.first_name,
        'last_name': p.user.last_name,
        'street': p.street,
        'city': p.city,
        'state': p.state,
        'zip_code': p.zip_code,
        'children': [{'id': c.id, 'first_name': c.user.first_name, 'last_name': c.user.last_name} for c in p.children]
    } for p in parents])

@app.route('/api/parents/<int:id>', methods=['GET'])
def get_parent(id):
    parent = db.session.get(Parent, id)
    if not parent:
        return jsonify({'error': 'Parent not found'}), 404
    return jsonify({
        'id': parent.id,
        'first_name': parent.user.first_name,
        'last_name': parent.user.last_name,
        'street': parent.street,
        'city': parent.city,
        'state': parent.state,
        'zip_code': parent.zip_code,
        'children': [{'id': c.id, 'first_name': c.user.first_name, 'last_name': c.user.last_name} for c in parent.children]
    })

@app.route('/api/parents', methods=['POST'])
def create_parent():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No input data provided'}), 400
    
    try:
        # Create user
        user = User(
            first_name=data['first_name'],
            last_name=data['last_name'],
            user_type=UserType.PARENT
        )
        db.session.add(user)
        db.session.flush()  # Get user id
        
        # Create parent
        parent = Parent(
            id=user.id,
            street=data['street'],
            city=data['city'],
            state=data['state'],
            zip_code=data['zip_code']
        )
        db.session.add(parent)
        db.session.commit()
        
        return jsonify({
            'id': parent.id,
            'first_name': parent.user.first_name,
            'last_name': parent.user.last_name,
            'street': parent.street,
            'city': parent.city,
            'state': parent.state,
            'zip_code': parent.zip_code,
            'children': []
        }), 201
    except IntegrityError:
        db.session.rollback()
        return jsonify({'error': 'Validation failed'}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/parents/<int:id>', methods=['PUT'])
def update_parent(id):
    parent = db.session.get(Parent, id)
    if not parent:
        return jsonify({'error': 'Parent not found'}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No input data provided'}), 400
    
    try:
        parent.user.first_name = data.get('first_name', parent.user.first_name)
        parent.user.last_name = data.get('last_name', parent.user.last_name)
        parent.street = data.get('street', parent.street)
        parent.city = data.get('city', parent.city)
        parent.state = data.get('state', parent.state)
        parent.zip_code = data.get('zip_code', parent.zip_code)
        
        db.session.commit()
        return jsonify({
            'id': parent.id,
            'first_name': parent.user.first_name,
            'last_name': parent.user.last_name,
            'street': parent.street,
            'city': parent.city,
            'state': parent.state,
            'zip_code': parent.zip_code,
            'children': [{'id': c.id, 'first_name': c.user.first_name, 'last_name': c.user.last_name} for c in parent.children]
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/parents/<int:id>', methods=['DELETE'])
def delete_parent(id):
    parent = db.session.get(Parent, id)
    if not parent:
        return jsonify({'error': 'Parent not found'}), 404
    
    try:
        db.session.delete(parent)
        db.session.commit()
        return '', 204
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

# Child routes
@app.route('/api/children', methods=['GET'])
def get_all_children():
    children = Child.query.all()
    return jsonify([{
        'id': c.id,
        'first_name': c.user.first_name,
        'last_name': c.user.last_name,
        'parent_id': c.parent_id,
        'parent': {
            'id': c.parent.id,
            'first_name': c.parent.user.first_name,
            'last_name': c.parent.user.last_name
        } if c.parent else None
    } for c in children])

@app.route('/api/children/<int:id>', methods=['GET'])
def get_child_by_id(id):
    child = db.session.get(Child, id)
    if not child:
        return jsonify({'error': 'Child not found'}), 404
    return jsonify({
        'id': child.id,
        'first_name': child.user.first_name,
        'last_name': child.user.last_name,
        'parent_id': child.parent_id,
        'parent': {
            'id': child.parent.id,
            'first_name': child.parent.user.first_name,
            'last_name': child.parent.user.last_name
        } if child.parent else None
    })

@app.route('/api/children/parent/<int:parent_id>', methods=['GET'])
def get_children_by_parent_id(parent_id):
    parent = db.session.get(Parent, parent_id)
    if not parent:
        return jsonify({'error': 'Parent not found'}), 404
    
    children = Child.query.filter_by(parent_id=parent_id).all()
    return jsonify([{
        'id': c.id,
        'first_name': c.user.first_name,
        'last_name': c.user.last_name
    } for c in children])

@app.route('/api/children', methods=['POST'])
def create_child():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No input data provided'}), 400
    
    if 'parent_id' not in data:
        return jsonify({'error': 'Parent ID is required'}), 400
    
    parent = db.session.get(Parent, data['parent_id'])
    if not parent:
        return jsonify({'error': 'Parent not found'}), 404
    
    try:
        # Create user
        user = User(
            first_name=data['first_name'],
            last_name=data['last_name'],
            user_type=UserType.CHILD
        )
        db.session.add(user)
        db.session.flush()
        
        # Create child
        child = Child(
            id=user.id,
            parent_id=parent.id
        )
        db.session.add(child)
        db.session.commit()
        
        return jsonify({
            'id': child.id,
            'first_name': child.user.first_name,
            'last_name': child.user.last_name,
            'parent_id': child.parent_id
        }), 201
    except IntegrityError:
        db.session.rollback()
        return jsonify({'error': 'Validation failed'}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/children/<int:id>', methods=['PUT'])
def update_child(id):
    child = db.session.get(Child, id)
    if not child:
        return jsonify({'error': 'Child not found'}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No input data provided'}), 400
    
    if 'parent_id' in data:
        parent = db.session.get(Parent, data['parent_id'])
        if not parent:
            return jsonify({'error': 'Parent not found'}), 404
        child.parent_id = data['parent_id']
    
    if 'first_name' in data or 'last_name' in data:
        if 'first_name' in data:
            child.user.first_name = data['first_name']
        if 'last_name' in data:
            child.user.last_name = data['last_name']
    
    try:
        db.session.commit()
        return jsonify({
            'id': child.id,
            'first_name': child.user.first_name,
            'last_name': child.user.last_name,
            'parent_id': child.parent_id
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/children/<int:id>', methods=['DELETE'])
def delete_child(id):
    child = db.session.get(Child, id)
    if not child:
        return jsonify({'error': 'Child not found'}), 404
    
    try:
        db.session.delete(child)
        db.session.commit()
        return '', 204
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
