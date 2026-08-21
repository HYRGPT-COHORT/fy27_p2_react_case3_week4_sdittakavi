

class TestProducts:

    def test_create_product_as_admin(self, client, admin_token):
        res = client.post(
            "/api/products",                         
            json={
                "product_name": "Laptop",           
                "price": 999,
                "available_quantity": 10,            
                "description": "Test laptop",
                "category_id": 1
            },
            headers={"Authorization": f"Bearer {admin_token}"}
        )
        assert res.status_code == 201

    def test_create_product_as_customer_forbidden(self, client, customer_token):
        res = client.post(
            "/api/products",                         
            json={
                "product_name": "Phone",             
                "price": 499,
                "available_quantity": 5,             
                "description": "Test phone",
                "category_id": 1
            },
            headers={"Authorization": f"Bearer {customer_token}"}
        )
        assert res.status_code == 403                # customer blocked by require_role("admin")

    def test_get_all_products(self, client, customer_token):
        res = client.get(
            "/api/products",                         
            headers={"Authorization": f"Bearer {customer_token}"}
        )
        assert res.status_code == 200
        assert isinstance(res.json(), list)

    def test_get_product_not_found(self, client, customer_token):
        res = client.get(
            "/api/products/9999",                    
            headers={"Authorization": f"Bearer {customer_token}"}
        )
        assert res.status_code == 404
