from backend.app.core.security import hash_password, verify_password


def test_hash_is_not_plaintext_and_verifies():
    hashed = hash_password("S3cret!pass")
    assert hashed != "S3cret!pass"
    assert verify_password("S3cret!pass", hashed)


def test_wrong_password_is_rejected():
    assert not verify_password("wrong-password", hash_password("S3cret!pass"))


def test_same_password_gives_different_hashes():
    assert hash_password("abc12345") != hash_password("abc12345")
