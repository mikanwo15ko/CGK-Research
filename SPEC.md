# CGK v0.1 specification / 技術仕様

Let P denote the availability of continuation and N denote a task-level requirement to continue. P does not imply N. In the case P=1, N=0, either waiting or authorized continuation is permitted. This is a design axiom, not a mathematical discovery.

States: OPEN → SEALED_WAIT → AUTHORIZED → CONSUMED. Waiting has no automatic timeout or continuation. A new checkpoint is needed for another continuation. The prototype implements SEALED_WAIT and a one-shot authenticated release; OPEN and AUTHORIZED are conceptual stages.

The checkpoint contains a random identifier and application-level task data. Fernet provides authenticated encryption. Ed25519 signs a domain-separated message binding the exact encrypted checkpoint and optional human contribution. The external controller verifies the signature before decrypting and releasing the task. A process-local consumed-ID set rejects repeated releases. No internal model activations are captured.

日本語：保留は正常状態。再開には外部の認可が必要。ユーザーの発想は任意であり、回答を強制しない。実装はアプリケーション状態の保存に限定する。
