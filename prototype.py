"""CGK application checkpoint demo; not an LLM or production security system."""
import json
import secrets
import hashlib
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey


def authorization_message(token: bytes, contribution: str = "") -> bytes:
    return b"CGK-v0.1-resume\x00" + hashlib.sha256(token).digest() + contribution.encode("utf-8")


class Controller:
    def __init__(self, key, authorized_public_key):
        self.cipher = Fernet(key)
        self.public_key = authorized_public_key
        self.consumed = set()

    def seal(self, task: dict) -> bytes:
        payload = {"id": secrets.token_hex(16), "task": task}
        return self.cipher.encrypt(json.dumps(payload).encode())

    def resume(self, token: bytes, signature: bytes, contribution: str = "") -> dict:
        self.public_key.verify(signature, authorization_message(token, contribution))
        payload = json.loads(self.cipher.decrypt(token))
        if payload["id"] in self.consumed:
            raise ValueError("Checkpoint already consumed")
        self.consumed.add(payload["id"])
        return {"task": payload["task"], "human_contribution": contribution}


def main():
    human = Ed25519PrivateKey.generate()
    controller = Controller(Fernet.generate_key(), human.public_key())
    token = controller.seal({"topic": "Quantum games", "question": "Is computation itself entertainment?"})
    print("CGK: waiting. No continuation required.")
    # Explicit simulated human authorization, not an automatic controller action.
    contribution = "Exploration can be fun without a goal."
    signature = human.sign(authorization_message(token, contribution))
    print("Authorized demo release:", controller.resume(token, signature, contribution))


if __name__ == "__main__":
    main()
