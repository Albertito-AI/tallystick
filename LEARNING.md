# When six corners become four

**Tallystick · A 10-minute exercise in reconstructing a changing result.** The match and source roles are fictional. You can work from the [recorded replay](docs/demo/recorded-run.json) without installing anything.

A match analyst asks whether the second half contained at least five corners. A minute later the analyst asks why the answer changed. A final score alone cannot answer the second question.

## Read the record in order

A *closure* is the supplied declaration that the observations for the period are complete, with a stated count. In this example the count must agree with the current observations. In `observed_stdout.stages`, locate these sequence numbers.

| Sequence | Evidence at that point | Recorded outcome |
| ---: | --- | --- |
| 3 and 5 | A provisional observation, then corroboration, with no closure | Pending |
| 13 | Six observations agree with closure revision 1 | Over, 6 |
| 15 | Corner 6 has been corrected. Closure revision 1 remains | Pending |

At sequence 15 the reason is `closure_count_mismatch`. A corrected observation can reopen the question even if the threshold would still be reached.

## Finish the replay

1. Predict what happens when the revised closure confirms five. Check sequence 17.
2. Compare the fact identifiers at sequences 17 and 20. Which two revisions explain the change in outcome?
3. At sequence 20 you can still see six corner identifiers. Why would counting those identifiers give the wrong answer?

<details>
<summary>Inspect the answer</summary>

Five meets the threshold, so sequence 17 records `over`. At sequence 20, `corner-5-r1` has become `corner-5-r2` and `closure-r2` has become `closure-r3`. The corrected count of four gives `under`. Earlier corrections remain relevant to the calculation. The list preserves references to those corrections, including the revised sixth corner.

A useful review note gives the sequence, the latest closure, the changed observation and the resulting count. A reader can then recover both the earlier decision and the reason for revising it.

</details>

Compare the [synthetic inputs](examples/synthetic-match.json) with the [verification notes](docs/demo/README.md). Verification covered 20 entries and six decisions against the supplied demonstration key. The key cannot independently establish what happened on a real pitch. The replay makes no financial settlement.
