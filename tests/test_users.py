
class TestRegister:
    def test_register_success(self, client):
        res = client.post("/api/users/register", json={
            "name": "NewUser",
            "email": "newuser@test.com",
            "password": "Pass@123",
            "mobile": "7777777777",
            "role": "customer"
        })
        assert res.status_code == 201
        assert res.json()["email"] == "newuser@test.com"

    def test_register_duplicate_email(self, client):
        data = {
            "name": "Dup",
            "email": "newuser@test.com",   # same email as above
            "password": "Pass@123",
            "mobile": "6666666666",
            "role": "customer"
        }
        res = client.post("/api/users/register", json=data)
        assert res.status_code == 400       # duplicate → bad request

    def test_register_invalid_email(self, client):
        res = client.post("/api/users/register", json={
            "name": "Bad",
            "email": "not-an-email",
            "password": "Pass@123",
            "mobile": "5555555555",
            "role": "customer"
        })
        assert res.status_code == 422       # validation error


class TestLogin:
    def test_login_success(self, client):
        res = client.post("/api/users/login", json={
            "email": "newuser@test.com",
            "password": "Pass@123"
        })
        assert res.status_code == 200
        assert "access_token" in res.json()

    def test_login_wrong_password(self, client):
        res = client.post("/api/users/login", json={
        "email": "newuser@test.com",
        "password": "WrongPass"
        })
        assert res.status_code == 400 

    def test_login_nonexistent_user(self, client):
        res = client.post("/api/users/login", json={
            "email": "ghost@test.com",
            "password": "Pass@123"
        })
        assert res.status_code == 404


class TestGetMe:
    def test_get_me_success(self, client, customer_token):
        res = client.get(
            "/api/users/me",
            headers={"Authorization": f"Bearer {customer_token}"}
        )
        assert res.status_code == 200
        assert "email" in res.json()

    def test_get_me_no_token(self, client):
        res = client.get("/api/users/me")
        assert res.status_code == 401
