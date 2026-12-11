# Security / 安全性

Threat model: an attacker may read, modify or replay a stored checkpoint or authorization but cannot access the controller's encryption key or the human signing key. The demo runs both roles in one process for illustration only.

Goals: checkpoint confidentiality, authenticated integrity, authorization binding, process-local replay rejection. No claim of post-quantum security, formal verification, or AI alignment. Encryption does not establish that reasoning is correct or safe. Metadata and timing can leak information. Key compromise defeats the corresponding protections. Replay protection is lost on restart; concurrent/distributed use requires atomic durable state. Production use needs isolated keys, identity binding, revocation, expiration policy, auditing, independent execution controls and security review. A malicious model could bypass a controller unless all relevant execution paths are externally enforced.

日本語：実運用不可。暗号化は推論内容の安全性を保証しない。モデル外部の強制機構、永続的な再実行防止、鍵管理が必要。耐量子性は主張しない。
