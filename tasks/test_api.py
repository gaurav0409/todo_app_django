import json
import pytest
from django.test import Client

@pytest.fixture
def client():
    return Client()

def test_create_and_get_task(client):
    payload = {"title": "Test Task", "description": "desc", "status": "pending"}
    res = client.post('/api/tasks/create/', data=json.dumps(payload), content_type='application/json')
    assert res.status_code == 201
    data = res.json()
    assert data['title'] == 'Test Task'

    task_id = data['id']
    get_res = client.get(f'/api/tasks/{task_id}/')
    assert get_res.status_code == 200
    t = get_res.json()
    assert t['id'] == task_id
    assert t['title'] == 'Test Task'

def test_update_and_delete_task(client):
    payload = {"title": "To Update", "description": "x", "status": "pending"}
    res = client.post('/api/tasks/create/', data=json.dumps(payload), content_type='application/json')
    assert res.status_code == 201
    task = res.json()
    tid = task['id']

    update = {"title": "Updated", "description": "y", "status": "done"}
    up_res = client.put(f'/api/tasks/{tid}/update/', data=json.dumps(update), content_type='application/json')
    assert up_res.status_code == 200
    up = up_res.json()
    assert up['title'] == 'Updated'
    assert up['status'] == 'done'

    del_res = client.delete(f'/api/tasks/{tid}/delete/')
    assert del_res.status_code == 200
    assert del_res.json().get('message') == 'Task deleted'

    # ensure not found
    nf = client.get(f'/api/tasks/{tid}/')
    assert nf.status_code == 404
