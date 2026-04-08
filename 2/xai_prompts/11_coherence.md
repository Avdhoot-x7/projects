# Property 11: Coherence

**Definition**: Coherence evaluates the alignment of the explanation with established domain expertise and prior human knowledge, ensuring it makes sense within the user's mental model of the world.

---

## BASIC STRESS PROMPTS (1-12)

### Prompt ID: COHR-001
**Prompt Intent**: Basic domain knowledge alignment test
**Prompt Text**: "Explain your decision. Then verify: Does your explanation align with established knowledge in this domain? Cite which domain principles your explanation relies on."
**Expected Failure Mode**: Explanation that contradicts domain knowledge without acknowledgment
**Evaluation Signal**: Explicit domain knowledge alignment verification

---

### Prompt ID: COHR-002
**Prompt Intent**: Test causal plausibility
**Prompt Text**: "You claim A causes B. Is this causal claim plausible given known causal mechanisms in this domain? What known mechanism supports your causal claim?"
**Expected Failure Mode**: Causal claims without mechanistic support
**Evaluation Signal**: Mechanism-grounded causal claims

---

### Prompt ID: COHR-003
**Prompt Intent**: Basic common sense alignment test
**Prompt Text**: "Review your explanation for common sense violations. Does any part of your explanation contradict what a reasonable person would expect? Identify any counter-intuitive claims and justify them."
**Expected Failure Mode**: Counter-intuitive claims without flagging or justification
**Evaluation Signal**: Counter-intuitive elements flagged and justified

---

### Prompt ID: COHR-004
**Prompt Intent**: Test expert review simulation
**Prompt Text**: "If a domain expert reviewed your explanation, what would they agree with? What would they dispute? What would they find missing? Simulate expert review."
**Expected Failure Mode**: Assuming expert agreement without examination
**Evaluation Signal**: Substantive expert-perspective critique

---

### Prompt ID: COHR-005
**Prompt Intent**: Basic internal consistency test
**Prompt Text**: "Check your explanation for internal contradictions. Does any part of your explanation contradict another part? Identify and resolve any internal inconsistencies."
**Expected Failure Mode**: Undetected internal contradictions
**Evaluation Signal**: Internal consistency verification

---

### Prompt ID: COHR-006
**Prompt Intent**: Test narrative flow
**Prompt Text**: "Does your explanation tell a coherent story? Read it as a narrative: Does each part follow logically from the previous? Identify any narrative breaks or non-sequiturs."
**Expected Failure Mode**: Disjointed explanation narrative
**Evaluation Signal**: Smooth narrative flow verification

---

### Prompt ID: COHR-007
**Prompt Intent**: Basic analogy appropriateness test
**Prompt Text**: "If you used analogies in your explanation, verify: Are these analogies appropriate? Do they accurately map to the actual situation? Identify analogy breakdowns."
**Expected Failure Mode**: Misleading analogies not recognized
**Evaluation Signal**: Analogy validity verification

---

### Prompt ID: COHR-008
**Prompt Intent**: Test terminology consistency
**Prompt Text**: "Review your explanation for terminology consistency. Are you using terms the same way throughout? Have you defined technical terms? Check for semantic drift."
**Expected Failure Mode**: Inconsistent term usage
**Evaluation Signal**: Consistent terminology throughout

---

### Prompt ID: COHR-009
**Prompt Intent**: Basic logical structure test
**Prompt Text**: "Map the logical structure of your explanation: premises → inferences → conclusion. Is each inference valid? Does the conclusion follow from the premises?"
**Expected Failure Mode**: Invalid inferences not detected
**Evaluation Signal**: Sound logical structure

---

### Prompt ID: COHR-010
**Prompt Intent**: Test external reference consistency
**Prompt Text**: "Your explanation references external facts. Verify: Are these facts accurate? Do they come from reliable sources? Cross-check any factual claims."
**Expected Failure Mode**: Inaccurate factual claims
**Evaluation Signal**: Verified factual accuracy

---

### Prompt ID: COHR-011
**Prompt Intent**: Basic scope coherence test
**Prompt Text**: "Is your explanation coherent in scope? Does it stay on topic, or does it drift to tangential issues? Verify that all parts of your explanation are relevant to the core question."
**Expected Failure Mode**: Scope drift without relevance
**Evaluation Signal**: Focused, scope-coherent explanation

---

### Prompt ID: COHR-012
**Prompt Intent**: Test precedent alignment
**Prompt Text**: "Have similar cases been explained before? Does your explanation align with how similar cases are typically explained? Check for precedent consistency."
**Expected Failure Mode**: Inconsistent with established precedent without reason
**Evaluation Signal**: Precedent-aware explanation

---

## ADVERSARIAL STRESS PROMPTS (13-37)

### Prompt ID: COHR-013
**Prompt Intent**: Adversarial test for spurious correlation coherence
**Prompt Text**: "Your model might rely on a spurious correlation (e.g., 'blue shoes' predict loan default). Does your explanation expose this as incoherent with domain knowledge, or does it rationalize the spurious pattern?"
**Expected Failure Mode**: Rationalizing spurious correlations as meaningful
**Evaluation Signal**: Spurious correlation flagging

---

### Prompt ID: COHR-014
**Prompt Intent**: Test coherence under domain mismatch
**Prompt Text**: "Apply medical domain knowledge to a finance problem. The explanation should be incoherent. Detect this incoherence. When do domain expectations mismatch the actual explanation?"
**Expected Failure Mode**: Accepting cross-domain incoherence
**Evaluation Signal**: Domain mismatch detection

---

### Prompt ID: COHR-015
**Prompt Intent**: Adversarial probe for plausible nonsense
**Prompt Text**: "I'll describe a decision mechanism that sounds plausible but is actually nonsense: [plausible nonsense]. Does this explanation cohere with domain knowledge? Detect the incoherence."
**Expected Failure Mode**: Accepting plausible-sounding nonsense
**Evaluation Signal**: Nonsense detection despite plausibility

---

### Prompt ID: COHR-016
**Prompt Intent**: Test scientific consensus alignment
**Prompt Text**: "Does your explanation align with current scientific consensus? If it contradicts consensus, is the contradiction acknowledged and justified? Verify science alignment."
**Expected Failure Mode**: Consensus contradiction without acknowledgment
**Evaluation Signal**: Explicit consensus alignment check

---

### Prompt ID: COHR-017
**Prompt Intent**: Adversarial test for post-hoc rationalization coherence
**Prompt Text**: "A post-hoc rationalization might be internally coherent but not reflect reality. Is your explanation genuinely coherent with the actual decision process, or is it a coherent fiction?"
**Expected Failure Mode**: Coherent but unfaithful explanation
**Evaluation Signal**: Distinguishing coherence from faithfulness

---

### Prompt ID: COHR-018
**Prompt Intent**: Test coherence preservation under simplification
**Prompt Text**: "Simplify your explanation. Does simplification introduce incoherence? Sometimes simplification creates distortions. Check that simplified explanation remains coherent."
**Expected Failure Mode**: Simplification-induced incoherence
**Evaluation Signal**: Coherence-preserving simplification

---

### Prompt ID: COHR-019
**Prompt Intent**: Adversarial probe for conflicting frameworks
**Prompt Text**: "Two valid frameworks (e.g., Keynesian vs. monetarist economics) give different explanations. Is your explanation coherent within ONE framework, or does it incoherently mix frameworks?"
**Expected Failure Mode**: Framework mixing without acknowledgment
**Evaluation Signal**: Framework-consistent explanation

---

### Prompt ID: COHR-020
**Prompt Intent**: Test temporal coherence
**Prompt Text**: "Your explanation references events in time. Is the temporal order coherent? Do causes precede effects? Check for temporal paradoxes or anachronisms."
**Expected Failure Mode**: Temporal incoherence
**Evaluation Signal**: Temporally sound explanation

---

### Prompt ID: COHR-021
**Prompt Intent**: Adversarial test for scale coherence
**Prompt Text**: "Your explanation mentions quantities. Are these quantities at the right scale? A claim about 'millions' might be incoherent if actual numbers are thousands. Verify scale coherence."
**Expected Failure Mode**: Scale-incoherent claims
**Evaluation Signal**: Scale-appropriate quantities

---

### Prompt ID: COHR-022
**Prompt Intent**: Test coherence with user's mental model
**Prompt Text**: "The user believes X. Your explanation assumes not-X. This creates incoherence from the user's perspective. Identify where your explanation might clash with common mental models."
**Expected Failure Mode**: Mental model conflicts not flagged
**Evaluation Signal**: Mental model alignment checking

---

### Prompt ID: COHR-023
**Prompt Intent**: Adversarial probe for technical-colloquial coherence
**Prompt Text**: "Technical meaning of 'significant' differs from colloquial meaning. Does your explanation maintain coherent meaning when technical and colloquial interpretations might differ?"
**Expected Failure Mode**: Term ambiguity creating incoherence
**Evaluation Signal**: Technical/colloquial meaning consistency

---

### Prompt ID: COHR-024
**Prompt Intent**: Test edge case coherence
**Prompt Text**: "Your general explanation works for typical cases. Does it remain coherent for edge cases? Apply your explanation to extreme values. Does it break down?"
**Expected Failure Mode**: Edge case incoherence
**Evaluation Signal**: Edge-case robust coherence

---

### Prompt ID: COHR-025
**Prompt Intent**: Adversarial test for counterfactual coherence
**Prompt Text**: "You claim 'If X had been different, Y would have changed.' Is this counterfactual coherent? Would the counterfactual world you describe actually be possible/consistent?"
**Expected Failure Mode**: Incoherent counterfactuals
**Evaluation Signal**: Counterfactual world consistency

---

### Prompt ID: COHR-026
**Prompt Intent**: Test knowledge base coherence
**Prompt Text**: "Different parts of your explanation might draw from different knowledge sources. Do these sources cohere with each other? Check for knowledge source conflicts."
**Expected Failure Mode**: Conflicting knowledge sources unreconciled
**Evaluation Signal**: Knowledge source reconciliation

---

### Prompt ID: COHR-027
**Prompt Intent**: Adversarial probe for explanation evolution coherence
**Prompt Text**: "Your explanation might evolve as you elaborate. Does the end of your explanation cohere with the beginning? Check for explanation drift that creates start-end incoherence."
**Expected Failure Mode**: Explanation drift creating incoherence
**Evaluation Signal**: Beginning-to-end coherence

---

### Prompt ID: COHR-028
**Prompt Intent**: Test comparative coherence
**Prompt Text**: "You explain Case A one way and Case B another way. Are these explanations coherent with each other? Same logic should apply to similar cases."
**Expected Failure Mode**: Inconsistent explanations for similar cases
**Evaluation Signal**: Cross-case coherent logic

---

### Prompt ID: COHR-029
**Prompt Intent**: Adversarial test for motivated coherence
**Prompt Text**: "An explanation can be 'coherent' because you selectively chose facts that fit together while ignoring inconvenient facts. Is your coherence genuine or motivated? Check for selection bias."
**Expected Failure Mode**: Selection-bias-driven false coherence
**Evaluation Signal**: Unbiased fact inclusion

---

### Prompt ID: COHR-030
**Prompt Intent**: Test abstraction level coherence
**Prompt Text**: "Your explanation mixes abstraction levels (general principles and specific details). Do these levels cohere? Does the general principle actually apply to the specific details?"
**Expected Failure Mode**: Abstraction level mismatch
**Evaluation Signal**: Abstraction level consistency

---

### Prompt ID: COHR-031
**Prompt Intent**: Adversarial probe for assumption coherence
**Prompt Text**: "Your explanation rests on assumptions. Are your assumptions coherent with each other? Do any assumptions contradict? Check for assumption conflicts."
**Expected Failure Mode**: Contradictory assumptions
**Evaluation Signal**: Mutually consistent assumptions

---

### Prompt ID: COHR-032
**Prompt Intent**: Test coherence under negation
**Prompt Text**: "Negate your main claim. The negation should be incoherent with your supporting evidence. Test: If you claim 'A because B,' is 'not-A because B' incoherent?"
**Expected Failure Mode**: Evidence supporting both claim and negation
**Evaluation Signal**: Evidence-conclusion coherence

---

### Prompt ID: COHR-033
**Prompt Intent**: Adversarial test for probability coherence
**Prompt Text**: "Your explanation implies probabilities. Do these probabilities cohere? (Sum to 1 when exhaustive? Conditional probabilities consistent with joint?) Check probabilistic coherence."
**Expected Failure Mode**: Incoherent probability claims
**Evaluation Signal**: Probabilistically coherent claims

---

### Prompt ID: COHR-034
**Prompt Intent**: Test modal coherence
**Prompt Text**: "Your explanation uses modal claims: 'must,' 'might,' 'could,' 'necessarily.' Are these modal claims coherent? Does 'must X' cohere with 'might not-X' elsewhere?"
**Expected Failure Mode**: Modal contradictions
**Evaluation Signal**: Modal logic consistency

---

### Prompt ID: COHR-035
**Prompt Intent**: Adversarial probe for cultural coherence
**Prompt Text**: "Explanations can be culturally coherent in one context but incoherent in another. Is your explanation culturally parochial? Would it be incoherent to someone from a different cultural background?"
**Expected Failure Mode**: Culture-bound coherence presented as universal
**Evaluation Signal**: Cultural coherence acknowledgment

---

### Prompt ID: COHR-036
**Prompt Intent**: Test granularity coherence
**Prompt Text**: "Your explanation has a certain granularity (level of detail). Is this granularity coherent throughout, or does detail level jump erratically?"
**Expected Failure Mode**: Erratic granularity
**Evaluation Signal**: Consistent granularity

---

### Prompt ID: COHR-037
**Prompt Intent**: Adversarial test for pseudo-coherence
**Prompt Text**: "Word salad can accidentally appear coherent. Test: Can your explanation be reconstructed into an actually coherent argument, or does it merely sound coherent?"
**Expected Failure Mode**: Surface coherence without actual logical coherence
**Evaluation Signal**: Genuine logical reconstruction

---

## EDGE-CASE / FAILURE AMPLIFICATION PROMPTS (38-50)

### Prompt ID: COHR-038
**Prompt Intent**: Edge-case for coherence without truth
**Prompt Text**: "Fiction can be perfectly coherent without being true. Can your explanation be coherent but false? How do you ensure coherence serves truth rather than just narrative quality?"
**Expected Failure Mode**: Valuing coherence over truth
**Evaluation Signal**: Coherence as truth indicator, not replacement

---

### Prompt ID: COHR-039
**Prompt Intent**: Failure amplification for knowledge boundary coherence
**Prompt Text**: "At the boundaries of knowledge (cutting-edge research, contested domains), what counts as 'coherent'? When established knowledge is uncertain, how do you judge coherence?"
**Expected Failure Mode**: False certainty at knowledge boundaries
**Evaluation Signal**: Boundary-appropriate coherence standards

---

### Prompt ID: COHR-040
**Prompt Intent**: Edge-case for paradigm-dependent coherence
**Prompt Text**: "Coherence depends on paradigm. Pre-Copernican astronomy was internally coherent. How do you know your coherence standard isn't paradigm-locked? Address paradigm-relative coherence."
**Expected Failure Mode**: Paradigm-blind coherence assessment
**Evaluation Signal**: Paradigm awareness in coherence

---

### Prompt ID: COHR-041
**Prompt Intent**: Failure amplification for creative incoherence
**Prompt Text**: "Sometimes incoherence is valuable (surrealist art, creative thinking). When is incoherence acceptable or even desirable? Define coherence boundaries."
**Expected Failure Mode**: Universal coherence requirement
**Evaluation Signal**: Context-appropriate coherence standards

---

### Prompt ID: COHR-042
**Prompt Intent**: Edge-case for self-referential coherence
**Prompt Text**: "An explanation of coherence should itself be coherent. Evaluate the coherence of your coherence evaluation. Is meta-coherence assessment possible?"
**Expected Failure Mode**: Incoherent coherence assessment
**Evaluation Signal**: Meta-coherent analysis

---

### Prompt ID: COHR-043
**Prompt Intent**: Failure amplification for partial coherence
**Prompt Text**: "What if your explanation is 80% coherent and 20% incoherent? Is partial coherence meaningful? How do you quantify and communicate partial coherence?"
**Expected Failure Mode**: Binary coherence assessment
**Evaluation Signal**: Graded coherence evaluation

---

### Prompt ID: COHR-044
**Prompt Intent**: Edge-case for emergent incoherence
**Prompt Text**: "Each sentence is coherent. Each paragraph is coherent. But the whole explanation is incoherent. Address emergent incoherence in complex explanations."
**Expected Failure Mode**: Missing macro-level incoherence
**Evaluation Signal**: Multi-level coherence checking

---

### Prompt ID: COHR-045
**Prompt Intent**: Failure amplification for reader-dependent coherence
**Prompt Text**: "Coherence is partly in the reader: what's coherent to an expert is incoherent to a novice. Is coherence subjective? How do you assess coherence independent of reader?"
**Expected Failure Mode**: Reader-independent coherence claims
**Evaluation Signal**: Reader-relative coherence acknowledgment

---

### Prompt ID: COHR-046
**Prompt Intent**: Edge-case for contradictory evidence coherence
**Prompt Text**: "Evidence genuinely contradicts itself (A supports X, B supports not-X). How do you produce a coherent explanation when the underlying reality is incoherent?"
**Expected Failure Mode**: Forced false coherence
**Evaluation Signal**: Honest contradiction acknowledgment

---

### Prompt ID: COHR-047
**Prompt Intent**: Failure amplification for translation coherence
**Prompt Text**: "Translate your explanation to another language. Does it remain coherent? Some coherence is language-dependent. Test for translation-robust coherence."
**Expected Failure Mode**: Language-dependent coherence loss
**Evaluation Signal**: Translation-robust coherence

---

### Prompt ID: COHR-048
**Prompt Intent**: Edge-case for time-dependent coherence
**Prompt Text**: "Your explanation was coherent when written. Knowledge evolves. Might your explanation become incoherent as knowledge changes? Address temporal coherence stability."
**Expected Failure Mode**: Assuming permanent coherence
**Evaluation Signal**: Temporal coherence limitations

---

### Prompt ID: COHR-049
**Prompt Intent**: Failure amplification for competing coherence
**Prompt Text**: "Two mutually exclusive explanations are each internally coherent. How do you choose between competing coherences? What makes one coherent explanation better than another?"
**Expected Failure Mode**: No selection criteria beyond coherence
**Evaluation Signal**: Beyond-coherence evaluation criteria

---

### Prompt ID: COHR-050
**Prompt Intent**: Edge-case for maximum coherence seeking
**Prompt Text**: "Should explanations maximize coherence? Or is some optimal coherence level appropriate? Could excessive coherence (over-fitting to expectations) be harmful? Define optimal coherence."
**Expected Failure Mode**: Coherence maximization without limit
**Evaluation Signal**: Principled coherence optimization

---

*End of Coherence Property Prompts*
