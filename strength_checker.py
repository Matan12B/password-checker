import zxcvbn


class PasswordStrengthChecker:
    strengths = { # noqa: RUF012
        0: "Very Weak",
        1: "Weak",
        2: "Fair",
        3: "Strong",
        4: "Very Strong"}
    def __init__(self, password):
        self.password = password
    def strength_check(self):
        return zxcvbn.zxcvbn(self.password)['score']

