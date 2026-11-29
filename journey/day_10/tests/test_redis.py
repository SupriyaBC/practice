
from fastapi.testclient import TestClient

from app.main import app, redis_client

client = TestClient(app)


def test_evaluation_is_saved_and_retrieved_from_redis():

    model_name = "model_test"

    # Step 1: Delete old test data, if any
    redis_client.delete(model_name)

    # Step 2: Submit a model for evaluation
    payload = {
        "name": model_name,
        "accuracy": 0.95,
        "latency": 150
    }

    response = client.post("/evaluate", json=payload)

    assert response.status_code == 200

    expected_result = response.json()

    # Step 3: Verify that the result is saved in Redis
    stored_result = redis_client.get(model_name)

    assert stored_result is not None

    # Step 4: Retrieve the result using the GET API
    retrieved_response = client.get(
        f"/results/{model_name}"
    )

    assert retrieved_response.status_code == 200

    # Step 5: Verify that the retrieved result matches
    assert retrieved_response.json() == expected_result

    # Step 6: Clean up test data
    redis_client.delete(model_name)
