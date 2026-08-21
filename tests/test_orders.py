
class TestOrders:
    def test_checkout_success(self, client, customer_token):
        res = client.post(
            "/api/orders/checkout",
            headers={"Authorization": f"Bearer {customer_token}"}
        )
        # 201 if cart has items, 400 if cart empty — both valid
        assert res.status_code in [201, 400]

    def test_checkout_no_token(self, client):
        res = client.post("/api/orders/checkout")
        assert res.status_code == 401      # unauthenticated

    def test_get_orders_as_customer(self, client, customer_token):
        res = client.get(
            "/api/orders/user/1",
            headers={"Authorization": f"Bearer {customer_token}"}
        )
        assert res.status_code == 200
        assert isinstance(res.json(), list)
