# CGK Research 🔓
## v0.1 — Research Preview

**Intelligence does not require its continuous execution.**

CGK explores cryptographically governed non-obligatory reasoning: an AI may preserve a resumable task without being required to complete it. A human may contribute a new idea, authorize continuation, or do nothing. CGK is a working research name, not a new cryptographic primitive.

The hypothesis is that optional, authenticated pauses can preserve human agency while reducing unnecessary inference. This is not yet an empirical result.

### Quick start

Requires Python 3.10+.

```sh
python -m pip install -r requirements.txt
python prototype.py
python -m unittest -v
```

The demo uses a mock reasoning task, not an actual LLM. It encrypts a task checkpoint, authenticates a human authorization using a separate Ed25519 key, and permits one continuation per checkpoint in the running process. Waiting requires no authorization or computation. See SPEC.md, SECURITY.md and EXPERIMENTS.md.

## 日本語

**知性が存在するために、知性が行使され続ける必要はない。**

CGKは、推論可能性と推論必要性を分離する研究構想である。AIが推論を完結できても、あえて保留し、人間が発想する余地を残す。人間が応答しなくても失敗とはみなさない。

暗号技術によって保留状態の機密性・真正性を保護し、再開権限をモデル外部に置く。本試作は既存暗号の組み合わせであり、新暗号方式でも実証済みのAI安全技術でもない。実際のモデル内部状態や隠れた思考過程は取得しない。

研究への批判、再現実験、関連研究の提案を歓迎する。新規性は未検証。

License: not yet selected; no open-source license is granted by this preview. The repository owner should select a license before public distribution.
