from jsonschema import validate
import pytest
import schemas
import api_helpers
from hamcrest import assert_that, contains_string, is_
 
'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
 
@pytest.fixture
def new_order():
    """Create a ‘clean’ order before test, and return order JSON."""
    payload = {
        "id": 123456,          # choose a safe, unique ID
        "petId": 42,
        "quantity": 3,
        "shipDate": "2025-11-18T12:00:00.000Z",
        "status": "placed",
        "complete": False
    }
    response = requests.post(f"{BASE_URL}/store/order", json=payload)
    assert response.status_code == 200, f"Order creation unexpected: {response.text}"
    return response.json()
 
 
def test_patch_store_order_status(new_order):
    """PATCH should update only status, not other fields."""
    order_id = new_order["id"]
 
    # Prepare patch payload
    patch_body = {"status": "delivered"}
 
    # Call the PATCH endpoint
    resp = requests.patch(f"{BASE_URL}/store/order/{order_id}", json=patch_body)
    assert resp.status_code == 200, f"PATCH failed: {resp.status_code}, {resp.text}"
 
    updated = resp.json()
 
    # Assert that only “status” changed
    assert updated["status"] == "delivered", "Status should be updated"
 
    # Assert other fields remain the same
    assert updated["id"] == new_order["id"]
    assert updated["petId"] == new_order["petId"]
    assert updated["quantity"] == new_order["quantity"]
    assert updated["shipDate"] == new_order["shipDate"]
    assert updated["complete"] == new_order["complete"]
 
 
def test_patch_store_order_not_found():
    """PATCH on non-existent order should return 404 (or appropriate error)."""
    non_existing_id = 99999999
    patch_body = {"status": "canceled"}
 
    resp = requests.patch(f"{BASE_URL}/store/order/{non_existing_id}", json=patch_body)
 
    # Customize based on how your API handles missing orders
    assert resp.status_code == 404, f"Expected 404 for non-existing order, got {resp.status_code}"
 
 