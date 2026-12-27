# Research protocol

[Goal and current objection](PLAN.md) · [Concepts](README.md) · [Methods](METHODS.md)

## The spiral

**Question → claim → discriminating case → evidence → reflection → revised question.**
The purpose of a cycle is to improve a defensible answer. A proof,
an impossibility or a counterexample can complete a cycle without a run.

## Series gate

Read the [cumulative answer](ASSESSMENT.md) and the relevant
[group conclusion](SERIES.md) before following its evidence. One local
result is not the whole answer to a defense question.

Prioritize the scientific foundation in the
[assessment rubric](../../.agents/skills/phd-assess/SKILL.md#priority-of-the-criteria).
Conceptual unity, mathematical substance and a constructive general result
guide selection. Literature, methodology, reproducibility and application work
serve a named dependency of that argument. They cannot compensate for its
absence. Numerical validity and full hardware costs remain mandatory for
claims that depend on them, even though their standalone improvement is secondary.

Before opening or extending a series, record in the private current handoff:

- The general claim and the precise objection it must remove. State the
  objection that would remain even if the proposed step succeeds.
- The indispensable link from this step to that claim. If the argument
  remains equally incomplete after success, select a stronger alternative.
- One discriminating test, a concrete effort ceiling and the stop condition.
  Default to one proof attempt or one bounded use of existing evidence.
- Whether to continue, consolidate, reformulate or close the series. A new
  network, lemma number or boundary case is not a reason to continue.

Return to the cumulative claim after at most three substantive attempts,
including unsuccessful attempts. This is a maximum before reassessment,
not a quota. If the remaining defense objection is unchanged and no
necessary intermediate step has been established, pause the branch. A
repeat needs a changed premise and an explicit comparison with abandoning
the branch. Long goals, compaction and model changes never reset this gate.

Publish one coherent argument with its supporting lemmas and limitations.
Record unsuccessful attempts compactly in that argument or its series
summary. Do not create a commit or history entry for each thought. Reusable
findings must not remain indefinitely in private drafts.

The structural checker bounds unreviewed history, summary length and growth
of large collections. It cannot certify novelty, proof validity or scientific
importance. Advancing a review marker requires reading the relevant result
and explicitly deciding whether the cumulative answer changes. The absence
of a failing check is never permission to continue an unproductive series.

### 1. Choose a weakness

Return to the [five questions](PLAN.md#questions-for-the-defense). Give priority
to the mathematical contribution (V1) and the missing connection (V2).
Check the last answer and the closest earlier attempt, including negative
results. Ask what even complete success could establish. Reject a step
whose best outcome changes only one measurement or implementation.

### 2. State the decision before spending resources

Answer four questions once per substantive step. Routine commands share one decision.

- **Gap.** Which answer is weak, under which assumptions, and what would change it?
- **Difference.** Which two explanations or choices compete? What changed since the closest attempt?
- **Outcomes.** What supports each alternative? What would falsify the hypothesis? When is the evidence inconclusive?
- **Cost.** What is the cheapest sufficient test, its stopping point and the reason to prefer it over stopping now?

If an answer is missing, narrow the question. Allow a bounded search for
a counterexample or a precise formulation when that is itself the decision.
Use the known graph and resource constraints first. Consult a primary source
for a specific unresolved assumption or novelty claim.

### Joint architecture and mapping comparisons

For a device claim, optimize the legal mapping separately for each
geometry and for each competing interface. A fixed-machine theorem
can stand on its own. State which variables it holds fixed.

1. **Fix the comparison.** Use the same graph family, input domain,
   receiver and deadline. State the allowed product throughput,
   precision modes, input and output bytes per tick, memory banks,
   capacity and vector service. Equal lane counts alone do not
   establish equal area or equal frequency.
2. **Choose hardware once for the family.** Vary reduction length
   K, output width N, physical partitions and independent reductions.
   Charge extra wires, ports and accumulation. Keep the hardware
   fixed across graphs unless reconfiguration is explicit and priced.
3. **Choose a mapping per graph.** Permit independent choices of
   spatial, channel and batch tiles, reduction splitting, packing,
   reuse, loop order, overlap and fusion. Compare implicit im2col
   and eligible Winograd variants at the same numerical contract.
   Account for tails, halo reuse, refill, partial sums, bank conflicts,
   transforms, live ranges, fill and drain. Price a runtime selector
   against the best feasible static plan with the same information.
4. **Find a change of decision.** First compare retiled software on
   the original array, then reshaped hardware with the original
   interface, then the proposed capability under the same budgets.
   Derive crossover conditions before sampling shapes. Report feasible
   schedules as upper bounds and class exclusions as lower bounds.
   If intervals overlap, report what remains undecided. Stop when a
   tie removes the rationale or further refinement cannot change it.

For example, consider one dense row with 128 input and 256 output
channels, byte operands and a 32-bit result per output. A 256×128
array takes two rectangular issues. A 128×256 array at the same
product count takes one, but its 1024-byte result still needs two
ticks on a 512-byte output port. This excludes a one-tick sustained
delivery rate on that port. Earlier vector fusion or a narrower
accepted result changes the premise. Recalculate both paths.

### Derive a replacement after a rejection

The transferable result is a rule that takes a graph, its observable
output and a resource budget and produces an implementable choice or
a precise limit. When an application disappoints, separate three cases.

- A counterexample satisfying all hypotheses invalidates the affected
  claim. Repair the claim before using it again.
- A sound lower bound rules out a particular design. Identify the
  resource or dependency it forces. Allow the compiler to remove it
  first, then derive the smallest justified change in capability.
- A sufficient test fails. The design may still work. Seek a stronger
  comparison before discarding it or requiring additional hardware.

Preserve a short comparison in the existing decision record. State
the invariant rule, changed premise, derived choice, falsifiable
prediction, strongest alternative and outcome. Keep the original
negative result. For a transfer test, fix the second workload and
its acceptance contract independently of the predicted advantage.
A parameter fitted after observing the result is development evidence.

For the 256-output example above, a 512-byte return budget permits at
most 16 bits per output for one row per tick. When the only reader
requires final 8-bit codes, moving the complete vector operation
before the return is a candidate. It needs 256 completed lanes per
tick. With a distinct byte skip per output, a shared 256-byte source
cannot supply both the 128 input bytes and 256 skip bytes per row
without reuse or another path. A second reader requiring full sums
also changes the legal cut. Derive and charge these requirements
before accepting the replacement. This example predicts necessary
service rates, without establishing a device speedup.

### 3. Descend only as far as necessary

Try a proof, construction or limiting case. Reuse an existing record next.
For a new measurement, freeze the prediction, tolerance, source of the
tolerance, control, unit and failure condition. Test a new workload only
when it changes a relevant assumption or supplies independent evidence.
Charge observation, fallback, movement, concurrent storage and vector work.
Compare against the best feasible static plan. An ideal controller unable
to improve the objective excludes further observer tuning under that model.

### 4. Return to the original questions

After a decision, contradiction or exhausted branch, compare the old
prediction against the new values at matched conditions. Recompute the
affected bound or identify which assumption failed. Ask which other
answers change and restate the strongest remaining objection. In
particular, distinguish relevance, proof, empirical support and priority.
A lower bound on one schedule can become a counterexample to a graph claim.

Continue only if another step could change the answer. Reopen an old
question when a new fact, model or method addresses its specific obstacle.
If the outcome changes only a number, stop that series. The next cycle
can revise the central idea. The application and the mechanism may change.

Compare continuation with narrowing the graph class or moving to an adjacent
scientific problem. Prefer preserving computation graphs and hardware
constraints as the connecting subject. The current breadth is revisable,
and accumulated work is evidence for choosing a direction, not an obligation
to retain it. A narrower claim still needs a substantive result and a useful
domain. Preserve the conclusions and limits of the previous formulation.
