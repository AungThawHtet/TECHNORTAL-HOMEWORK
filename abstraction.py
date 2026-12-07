class LoginSystem:
    def login(self, user_info):
        pass


class PasswordLogin(LoginSystem):
    def login(self, user_info):
        print(f"Checking username & password... Logged in as {user_info}")


class GoogleLogin(LoginSystem):
    def login(self, user_info):
        print(f"Connecting to Google... Logged in with Gmail: {user_info}")


class FingerprintLogin(LoginSystem):
    def login(self, user_info):
        print(f"Scanning fingerprint... Biometric verified for {user_info}")


if __name__ == "__main__":
    pass_auth = PasswordLogin()
    google_auth = GoogleLogin()
    bio_auth = FingerprintLogin()

    pass_auth.login("aung_aung_1234")
    google_auth.login("aungaung@gmail.com")
    bio_auth.login("Aung Aung")
