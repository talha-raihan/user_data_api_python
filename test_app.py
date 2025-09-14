import unittest
import json
from app import app
from models import db, User, Parent, Child, UserType

class UserDataAPITestCase(unittest.TestCase):
    
    def setUp(self):
        """Set up test client and database"""
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = app.test_client()
        
        with app.app_context():
            db.create_all()
    
    def tearDown(self):
        """Clean up after each test"""
        with app.app_context():
            db.session.remove()
            db.drop_all()
    
    def test_create_parent(self):
        """Test creating a parent"""
        data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'street': '123 Main St',
            'city': 'New York',
            'state': 'NY',
            'zip_code': '10001'
        }
        
        response = self.client.post('/api/parents', 
                                  data=json.dumps(data),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        response_data = json.loads(response.data)
        self.assertEqual(response_data['first_name'], 'John')
        self.assertEqual(response_data['last_name'], 'Doe')
        self.assertEqual(response_data['street'], '123 Main St')
    
    def test_get_all_parents(self):
        """Test getting all parents"""
        # Create a parent first
        parent_data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'street': '123 Main St',
            'city': 'New York',
            'state': 'NY',
            'zip_code': '10001'
        }
        self.client.post('/api/parents', 
                        data=json.dumps(parent_data),
                        content_type='application/json')
        
        response = self.client.get('/api/parents')
        self.assertEqual(response.status_code, 200)
        parents = json.loads(response.data)
        self.assertEqual(len(parents), 1)
        self.assertEqual(parents[0]['first_name'], 'John')
    
    def test_get_parent_by_id(self):
        """Test getting a specific parent"""
        # Create a parent first
        parent_data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'street': '123 Main St',
            'city': 'New York',
            'state': 'NY',
            'zip_code': '10001'
        }
        response = self.client.post('/api/parents', 
                                  data=json.dumps(parent_data),
                                  content_type='application/json')
        parent_id = json.loads(response.data)['id']
        
        response = self.client.get(f'/api/parents/{parent_id}')
        self.assertEqual(response.status_code, 200)
        parent = json.loads(response.data)
        self.assertEqual(parent['first_name'], 'John')
    
    def test_update_parent(self):
        """Test updating a parent"""
        # Create a parent first
        parent_data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'street': '123 Main St',
            'city': 'New York',
            'state': 'NY',
            'zip_code': '10001'
        }
        response = self.client.post('/api/parents', 
                                  data=json.dumps(parent_data),
                                  content_type='application/json')
        parent_id = json.loads(response.data)['id']
        
        # Update the parent
        update_data = {
            'first_name': 'John',
            'last_name': 'Smith',
            'street': '456 Oak Ave',
            'city': 'Brooklyn',
            'state': 'NY',
            'zip_code': '11201'
        }
        response = self.client.put(f'/api/parents/{parent_id}',
                                 data=json.dumps(update_data),
                                 content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        updated_parent = json.loads(response.data)
        self.assertEqual(updated_parent['last_name'], 'Smith')
        self.assertEqual(updated_parent['street'], '456 Oak Ave')
    
    def test_delete_parent(self):
        """Test deleting a parent"""
        # Create a parent first
        parent_data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'street': '123 Main St',
            'city': 'New York',
            'state': 'NY',
            'zip_code': '10001'
        }
        response = self.client.post('/api/parents', 
                                  data=json.dumps(parent_data),
                                  content_type='application/json')
        parent_id = json.loads(response.data)['id']
        
        # Delete the parent
        response = self.client.delete(f'/api/parents/{parent_id}')
        self.assertEqual(response.status_code, 204)
        
        # Verify parent is gone
        response = self.client.get(f'/api/parents/{parent_id}')
        self.assertEqual(response.status_code, 404)
    
    def test_create_child(self):
        """Test creating a child"""
        # Create a parent first
        parent_data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'street': '123 Main St',
            'city': 'New York',
            'state': 'NY',
            'zip_code': '10001'
        }
        response = self.client.post('/api/parents', 
                                  data=json.dumps(parent_data),
                                  content_type='application/json')
        parent_id = json.loads(response.data)['id']
        
        # Create a child
        child_data = {
            'first_name': 'Jane',
            'last_name': 'Doe',
            'parent_id': parent_id
        }
        response = self.client.post('/api/children',
                                  data=json.dumps(child_data),
                                  content_type='application/json')
        
        self.assertEqual(response.status_code, 201)
        child = json.loads(response.data)
        self.assertEqual(child['first_name'], 'Jane')
        self.assertEqual(child['parent_id'], parent_id)
    
    def test_get_children_by_parent(self):
        """Test getting children by parent ID"""
        # Create a parent first
        parent_data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'street': '123 Main St',
            'city': 'New York',
            'state': 'NY',
            'zip_code': '10001'
        }
        response = self.client.post('/api/parents', 
                                  data=json.dumps(parent_data),
                                  content_type='application/json')
        parent_id = json.loads(response.data)['id']
        
        # Create a child
        child_data = {
            'first_name': 'Jane',
            'last_name': 'Doe',
            'parent_id': parent_id
        }
        self.client.post('/api/children',
                        data=json.dumps(child_data),
                        content_type='application/json')
        
        # Get children by parent ID
        response = self.client.get(f'/api/children/parent/{parent_id}')
        self.assertEqual(response.status_code, 200)
        children = json.loads(response.data)
        self.assertEqual(len(children), 1)
        self.assertEqual(children[0]['first_name'], 'Jane')
    
    def test_parent_with_children_relationship(self):
        """Test that parent-children relationship works correctly"""
        # Create a parent
        parent_data = {
            'first_name': 'John',
            'last_name': 'Doe',
            'street': '123 Main St',
            'city': 'New York',
            'state': 'NY',
            'zip_code': '10001'
        }
        response = self.client.post('/api/parents', 
                                  data=json.dumps(parent_data),
                                  content_type='application/json')
        parent_id = json.loads(response.data)['id']
        
        # Create two children
        child1_data = {
            'first_name': 'Jane',
            'last_name': 'Doe',
            'parent_id': parent_id
        }
        child2_data = {
            'first_name': 'Bob',
            'last_name': 'Doe',
            'parent_id': parent_id
        }
        self.client.post('/api/children',
                        data=json.dumps(child1_data),
                        content_type='application/json')
        self.client.post('/api/children',
                        data=json.dumps(child2_data),
                        content_type='application/json')
        
        # Get parent with children
        response = self.client.get(f'/api/parents/{parent_id}')
        self.assertEqual(response.status_code, 200)
        parent = json.loads(response.data)
        self.assertEqual(len(parent['children']), 2)
        self.assertEqual(parent['children'][0]['first_name'], 'Jane')
        self.assertEqual(parent['children'][1]['first_name'], 'Bob')

if __name__ == '__main__':
    unittest.main()
