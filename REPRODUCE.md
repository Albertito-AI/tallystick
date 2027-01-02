# Tallystick · Reproducibility exercise

**A correcting entry arrives after close. What was known at the earlier cut-off?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/tallystick/tree/6333d6a38d2830bee1e9a33a50166c05fe4b5c9b). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Reconstruct the balance at the original cut-off. Apply the correction in a separate replay and reconcile the difference.

**Boundary of the conclusion**
A later corrected balance cannot replace the historical record.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/tallystick/blob/6333d6a38d2830bee1e9a33a50166c05fe4b5c9b/README.md)
- [docs/agent-interface.md](https://github.com/Albertito-AI/tallystick/blob/6333d6a38d2830bee1e9a33a50166c05fe4b5c9b/docs/agent-interface.md)
- [docs/settlement-semantics.md](https://github.com/Albertito-AI/tallystick/blob/6333d6a38d2830bee1e9a33a50166c05fe4b5c9b/docs/settlement-semantics.md)
- [docs/batch-simulator.md](https://github.com/Albertito-AI/tallystick/blob/6333d6a38d2830bee1e9a33a50166c05fe4b5c9b/docs/batch-simulator.md)

## Compare the workflow

Replay the same fictional series of scoring events before and after an authorised correction.

Use [Python eventsourcing](https://eventsourcing.readthedocs.io/en/stable/topics/tutorial/part1.html) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Correct final score, preserved event history and number of divergent replays.
- **Scope** Fix ordering and correction semantics. Do not use live match data.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
2a228ca383f2991b8b1d91abcced878b83a403dcdc672ab015d62ef6aaad3f55  README.md
62fbf1ae7704671b5c7df3fde266ad97582ecc562bd5916f974aec496691f51a  docs/agent-interface.md
cb4edc21d269cca7a1b0c4b705c7736f59928c1ccdc716a4615a4f555183c50e  docs/settlement-semantics.md
89d92007555edf182f4ccf2676ccabb38c5c50442eab86cf15c4dbbc8902ee2f  docs/batch-simulator.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
