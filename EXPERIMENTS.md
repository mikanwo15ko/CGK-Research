# Proposed experiments / 実験計画

Compare the same LLM under (A) direct answers, (B) short answers, (C) mandatory clarification, and (D) CGK optional pause with authenticated resume. Randomize prompts and order; use matched token budgets and model settings. Include ambiguous, exploratory and factual tasks. Do not withhold urgent safety information.

Measure answer correctness, human-rated autonomy, cognitive burden, optional new ideas, unwanted follow-up frequency, total latency and tokens. No response is a valid outcome, not automatically a failure. Report missing data separately. Test whether CGK offers benefits beyond brevity or asking questions. Obtain consent before recording human interactions.

Security tests: tampered ciphertext, wrong signing key, changed human contribution, cross-checkpoint signature reuse, replay. Future work: durable replay protection, real model integration and independent security review.

Related areas to review: mixed-initiative interaction, human-in-the-loop inference, interruptibility, authenticated encryption, capability-based authorization. No novelty claim before a literature review.

日本語：同一モデルで通常回答・短文回答・必須質問・CGKを比較する。発想数だけでなく負担、自由度、正確性、計算量を測定する。実験結果はまだない。
