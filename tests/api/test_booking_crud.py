import pytest
import json
from pathlib import Path
from config import HEADERS, BASE_URL, BOOK_ENDPOINT, AUTH_ENDPOINT


def data_load():
    path = Path(__file__).parent / "data.json"
    with open(path) as f:
        return json.load(f)
    

def test_full_booking_lifecycle(playwright):
    data = data_load()

    auth_context = playwright.request.new_context(base_url=BASE_URL)
    auth = auth_context.post(AUTH_ENDPOINT, data=data["auth"])
    assert auth.status == 200
    token = auth.json()["token"]
    auth_context.dispose()


    request = playwright.request.new_context(base_url=BASE_URL,
        extra_http_headers={**HEADERS, "Cookie": f"token={token}"} )


    create_resp = request.post(f"{BOOK_ENDPOINT}", data=data["reservation"])
    assert create_resp.status == 200
    booking_id = create_resp.json()["bookingid"]
    print(f"✅ Booking created. ID: {booking_id}")


    put_resp = request.put(f"{BOOK_ENDPOINT}/{booking_id}", data=data["updated_booking"])
    assert put_resp.status == 200
    assert put_resp.json()["firstname"] == "Jonathan"
    assert put_resp.json()["additionalneeds"] == "Breakfast"
    print(f"✅ Booking updated successfully.")


    patch_resp = request.patch(f"{BOOK_ENDPOINT}/{booking_id}", data=data["partial_update"])
    assert patch_resp.status == 200
    assert patch_resp.json()["firstname"] == "Nina"
    assert patch_resp.json()["totalprice"] == 222
    print(f"✅ Booking partially updated successfully.")


    delete_resp = request.delete(f"{BOOK_ENDPOINT}/{booking_id}")
    assert delete_resp.status == 201
    print(f"✅ Booking {booking_id} deleted successfully.")

    get_resp = request.get(f"{BOOK_ENDPOINT}/{booking_id}")
    assert get_resp.status == 404
    print(f"✅ GET: 404 confirmed, booking no longer exists.")

    request.dispose()










