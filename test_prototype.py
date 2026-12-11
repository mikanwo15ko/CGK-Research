import unittest
from cryptography.fernet import Fernet, InvalidToken
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from prototype import Controller, authorization_message

class CGKTests(unittest.TestCase):
    def setUp(self):
        self.human = Ed25519PrivateKey.generate()
        self.c = Controller(Fernet.generate_key(), self.human.public_key())
        self.t = self.c.seal({"question": "Why?"})

    def sign(self, token=None, contribution=""):
        return self.human.sign(authorization_message(self.t if token is None else token, contribution))

    def test_wait(self):
        self.assertEqual(self.c.consumed, set())

    def test_resume(self):
        self.assertEqual(self.c.resume(self.t, self.sign())["task"], {"question": "Why?"})

    def test_replay(self):
        sig = self.sign()
        self.c.resume(self.t, sig)
        with self.assertRaises(ValueError): self.c.resume(self.t, sig)

    def test_wrong_key(self):
        sig = Ed25519PrivateKey.generate().sign(authorization_message(self.t))
        with self.assertRaises(InvalidSignature): self.c.resume(self.t, sig)

    def test_changed_contribution(self):
        with self.assertRaises(InvalidSignature): self.c.resume(self.t, self.sign(), "changed")

    def test_cross_checkpoint(self):
        with self.assertRaises(InvalidSignature): self.c.resume(self.c.seal({}), self.sign())

    def test_tamper(self):
        bad = b"X" + self.t[1:]
        with self.assertRaises(InvalidToken): self.c.resume(bad, self.sign(bad))

if __name__ == "__main__": unittest.main()
