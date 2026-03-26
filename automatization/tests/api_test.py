from models import posts
import pytest

@pytest.mark.parametrize("post_id", [1, 2, 5, 10]) 
def test_get_different_posts(client, post_id):
    response = client.get_post(post_id)
    assert response.status_code == 200
    
    post = posts.Post(**response.json())
    assert post.id == post_id

