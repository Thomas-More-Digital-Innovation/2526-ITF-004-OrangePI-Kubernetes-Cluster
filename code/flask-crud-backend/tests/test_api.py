import json

def test_index(client):
    """Test the root endpoint."""
    response = client.get('/')
    assert response.status_code == 200
    data = json.loads(response.data.decode('utf-8'))
    assert data['message'] == 'Flask CRUD API'

def test_create_and_get_entry(client):
    """Test creating an entry and then retrieving all entries."""
    # Create entry
    response = client.post('/entries', data=json.dumps({
        'title': 'Test Title',
        'description': 'Test Description'
    }), content_type='application/json')
    
    assert response.status_code == 201
    data = json.loads(response.data.decode('utf-8'))
    assert data['title'] == 'Test Title'
    
    # Get entries
    response = client.get('/entries')
    assert response.status_code == 200
    data = json.loads(response.data.decode('utf-8'))
    assert len(data) == 1
    assert data[0]['title'] == 'Test Title'

def test_toggle_entry(client):
    """Test toggling the status of an entry."""
    # Create entry
    client.post('/entries', data=json.dumps({
        'title': 'Toggle Test',
        'description': 'Toggle Desc'
    }), content_type='application/json')
    
    # Get entry ID (assuming it's 1 since it's a fresh in-memory db)
    response = client.get('/entries')
    entry_id = json.loads(response.data.decode('utf-8'))[0]['id']
    
    # Toggle status
    response = client.patch(f'/entries/{entry_id}/toggle')
    assert response.status_code == 200
    data = json.loads(response.data.decode('utf-8'))
    assert data['status'] is True
    
    # Toggle back
    response = client.patch(f'/entries/{entry_id}/toggle')
    assert response.status_code == 200
    data = json.loads(response.data.decode('utf-8'))
    assert data['status'] is False

def test_delete_entry(client):
    """Test deleting an entry."""
    # Create entry
    client.post('/entries', data=json.dumps({
        'title': 'Delete Me',
        'description': 'Delete Desc'
    }), content_type='application/json')
    
    # Get entry ID
    response = client.get('/entries')
    entry_id = json.loads(response.data.decode('utf-8'))[0]['id']
    
    # Delete entry
    response = client.delete(f'/entries/{entry_id}')
    assert response.status_code == 200
    
    # Check if gone
    response = client.get('/entries')
    data = json.loads(response.data.decode('utf-8'))
    assert len(data) == 0
