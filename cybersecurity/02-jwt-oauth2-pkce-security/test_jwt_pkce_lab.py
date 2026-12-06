import unittest

from jwt_pkce_lab import (
    RefreshTokenFamilyStore,
    _b64url_encode,
    generate_pkce_pair,
    sign_jwt,
    verify_jwt,
    verify_pkce,
)


class JwtPkceLabTests(unittest.TestCase):
    def setUp(self):
        self.secret = b"test-secret-key-minimum-32-bytes"

    def test_rejects_alg_none_and_expired_jwt(self):
        tok = sign_jwt({"sub": "u1", "aud": "billing", "iss": "idp"}, self.secret, ttl_sec=60, now=1000)
        self.assertEqual(verify_jwt(tok, self.secret, "billing", "idp", now=1030)["sub"], "u1")

        _, payload_b64, _ = tok.split(".")
        none_hdr = _b64url_encode(b'{"alg":"none","typ":"JWT"}')
        forged = f"{none_hdr}.{payload_b64}."
        with self.assertRaises(PermissionError):
            verify_jwt(forged, self.secret, "billing", "idp", now=1030)
        with self.assertRaises(PermissionError):
            verify_jwt(tok, self.secret, "billing", "idp", now=1061)

    def test_pkce_and_refresh_replay_revokes_family(self):
        ver, ch = generate_pkce_pair()
        self.assertTrue(verify_pkce(ver, ch))
        self.assertFalse(verify_pkce(ver + "tamper", ch))

        store = RefreshTokenFamilyStore()
        t1 = store.issue_session("fam-1", "u1")
        t2 = store.rotate("fam-1", t1)
        with self.assertRaises(PermissionError):
            store.rotate("fam-1", t1)  # Attacker replays rotated token
        with self.assertRaises(PermissionError):
            store.rotate("fam-1", t2)  # Legitimate token also blocked once family revoked


if __name__ == "__main__":
    unittest.main()
