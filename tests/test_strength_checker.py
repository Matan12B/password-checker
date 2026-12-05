from strength_checker import PasswordStrengthChecker


def test_weak_password():
    checker = PasswordStrengthChecker("123456")
    assert checker.strength_check() <= 1

def test_strong_password():
    checker = PasswordStrengthChecker("2Ub!{V%kr=B(qhI")
    assert checker.strength_check() >= 3

def test_score_is_between_0_and_4():
  checker = PasswordStrengthChecker("hello123")
  assert 0 <= checker.strength_check() <= 4

def test_every_score_has_a_label():
  for score in range(5):
      assert score in PasswordStrengthChecker.strengths

def test_label_matches_score():
  checker = PasswordStrengthChecker("123456")
  score = checker.strength_check()
  assert checker.strengths[score] in ("Very Weak", "Weak")

def test_password_is_stored():
  checker = PasswordStrengthChecker("abc")
  assert checker.password == "abc"