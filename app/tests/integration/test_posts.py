import pytest


def test_create_post_success(setup_testing_db, client, post_good_data, post_data_returned):
    response = client.post("/posts/", json=post_good_data)
        
    assert response.status_code == 201
    
    data = response.json()
    assert data.keys() == post_data_returned.keys()
    

def test_create_post_validation_error(setup_testing_db, client, bad_data):
    response = client.post("/posts/", json=bad_data)
    
    assert response.status_code == 400
    

def test_read_post_with_valid_data(setup_testing_db, client, adding_data_in_db):
    response = client.get("/posts/80")
    
    assert response.status_code == 200
    

def test_read_post_not_found(setup_testing_db, client):
    response = client.get("/posts/404")
    
    assert response.status_code == 404
    

def test_update_post_seccess(
    setup_testing_db,
    client,
    put_data_good,
    adding_data_in_db,
):
    response = client.put("/posts/80", json=put_data_good)
    
    assert response.status_code == 200
    data_returned = response.json()
    assert data_returned['id'] == 80
    assert data_returned['title'] == put_data_good['title']
    assert data_returned['content'] == put_data_good['content']
    assert data_returned['category'] == put_data_good['category']
    assert data_returned['tags'] == put_data_good['tags']
    

def test_update_post_bad_data(
    setup_testing_db,
    bad_data,
    adding_data_in_db,
    client
):
    response = client.put("/posts/80", json=bad_data)
    
    assert response.status_code == 400
    

def test_update_post_id_not_found_in_db(
    setup_testing_db,
    put_data_good,
    adding_data_in_db,
    client
):
    response = client.put("/posts/144", json=put_data_good)
    
    assert response.status_code == 404
    

def test_delete_post_success(adding_data_in_db, setup_testing_db, client):
    response = client.delete("/posts/80")
    
    response.status_code == 204


def test_delete_post_id_not_found_in_db(adding_data_in_db, setup_testing_db, client):
    response = client.delete("/posts/144")
    
    assert response.status_code == 404
    

def test_read_users(client, setup_testing_db, adding_multiple_data_in_db):
    response = client.get("/posts/")
    
    assert response.status_code == 200
    

@pytest.mark.usefixtures("setup_testing_db", "adding_multiple_data_in_db")
def test_read_users_with_filter(client):
    response = client.get("/posts/?tag=JavaScript")
    
    assert response.status_code == 200
    for r in response.json():
        assert "JavaScript" in r.get("tags")