class AuthService:
    
    def login(self, credentials):
        return {"message": "User logged in", "credentials": credentials}
    
    def register(self, user_data):
        return {"message": "User registered", "user_data": user_data}