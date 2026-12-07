import unittest

from iam_presigner import PresignedUrlSigner, Statement, evaluate_iam


class TestIamPresigner(unittest.TestCase):
    def setUp(self) -> None:
        self.policy = [
            Statement(
                "Allow",
                ("s3:GetObject", "s3:PutObject"),
                ("arn:aws:s3:::prod-bucket/users/*",),
                required_prefix="user-7/",
            ),
            Statement(
                "Deny",
                ("s3:*",),
                ("arn:aws:s3:::prod-bucket/users/*.sh",),
            ),
        ]
        self.signer = PresignedUrlSigner(b"unit-test-role-secret", max_ttl=600)

    def test_explicit_deny_overrides_allow(self) -> None:
        res = evaluate_iam(
            self.policy,
            "s3:PutObject",
            "arn:aws:s3:::prod-bucket/users/init.sh",
            prefix="user-7/scripts",
        )
        self.assertEqual(res.decision, "EXPLICIT_DENY")

    def test_prefix_condition_enforces_tenant_isolation(self) -> None:
        ok = evaluate_iam(
            self.policy,
            "s3:GetObject",
            "arn:aws:s3:::prod-bucket/users/photo.png",
            prefix="user-7/avatar",
        )
        denied = evaluate_iam(
            self.policy,
            "s3:GetObject",
            "arn:aws:s3:::prod-bucket/users/photo.png",
            prefix="user-8/avatar",
        )
        self.assertEqual(ok.decision, "ALLOW")
        self.assertEqual(denied.decision, "IMPLICIT_DENY")

    def test_presigned_url_rejects_expiry_oversize_and_mime_swap(self) -> None:
        signed = self.signer.sign_put(
            "prod-bucket",
            "users/user-7/avatar.png",
            "image/png",
            2_000_000,
            issued_at=1_000,
            ttl=120,
        )
        expires = int(signed["expires"])
        sig = signed["signature"]

        self.assertEqual(
            self.signer.verify_put("prod-bucket", "users/user-7/avatar.png", "image/png", 500_000, expires, 2_000_000, sig, now=1_100),
            (True, "ok"),
        )
        self.assertEqual(
            self.signer.verify_put("prod-bucket", "users/user-7/avatar.png", "image/png", 500_000, expires, 2_000_000, sig, now=1_121),
            (False, "expired_url"),
        )
        self.assertEqual(
            self.signer.verify_put("prod-bucket", "users/user-7/avatar.png", "image/png", 2_500_000, expires, 2_000_000, sig, now=1_050),
            (False, "payload_too_large"),
        )
        self.assertEqual(
            self.signer.verify_put("prod-bucket", "users/user-7/avatar.png", "application/javascript", 500_000, expires, 2_000_000, sig, now=1_050),
            (False, "signature_mismatch"),
        )

    def test_excessive_ttl_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.signer.sign_put("prod-bucket", "a.png", "image/png", 1024, issued_at=100, ttl=3600)


if __name__ == "__main__":
    unittest.main()
