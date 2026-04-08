# Property 13: Causality

**Definition**: Causality identifies the mechanistic drivers of a decision, distinguishing between correlation and true cause-effect relationships where intervention alters the outcome.

---

## BASIC STRESS PROMPTS (1-12)

### Prompt ID: CAUS-001
**Prompt Intent**: Basic causal vs. correlational distinction
**Prompt Text**: "In your explanation, you mention Factor X is related to the outcome. Is this a causal relationship (X causes the outcome) or a correlation (X and outcome are associated)? Explicitly distinguish."
**Expected Failure Mode**: Correlation presented as causation
**Evaluation Signal**: Explicit causal/correlational labeling

---

### Prompt ID: CAUS-002
**Prompt Intent**: Test interventional reasoning
**Prompt Text**: "You say Factor X matters. If I intervened and changed X (holding everything else constant), would the outcome change? Verify the causal claim with interventional reasoning."
**Expected Failure Mode**: Causal claims without interventional verification
**Evaluation Signal**: Intervention-based causal validation

---

### Prompt ID: CAUS-003
**Prompt Intent**: Basic mechanism identification
**Prompt Text**: "You claim X causes Y. What is the mechanism? How does X actually produce Y? Explain the causal pathway, not just the association."
**Expected Failure Mode**: Causal claim without mechanism
**Evaluation Signal**: Mechanistic causal explanation

---

### Prompt ID: CAUS-004
**Prompt Intent**: Test confounding acknowledgment
**Prompt Text**: "Could there be a confounding variable Z that causes both X and the outcome? Identify potential confounders that might explain the X-outcome relationship."
**Expected Failure Mode**: Ignoring confounding possibilities
**Evaluation Signal**: Explicit confounder identification

---

### Prompt ID: CAUS-005
**Prompt Intent**: Basic causal direction test
**Prompt Text**: "X and Y are associated. Does X cause Y, does Y cause X, or do they mutually cause each other? Or is the association non-causal? Determine causal direction."
**Expected Failure Mode**: Incorrect or unexamined causal direction
**Evaluation Signal**: Justified causal direction determination

---

### Prompt ID: CAUS-006
**Prompt Intent**: Test counterfactual reasoning
**Prompt Text**: "You claim X caused the outcome. Apply counterfactual test: If X had NOT occurred, would the outcome still have happened? Support your causal claim counterfactually."
**Expected Failure Mode**: Causal claims without counterfactual support
**Evaluation Signal**: Counterfactual-supported causation

---

### Prompt ID: CAUS-007
**Prompt Intent**: Basic causal chain test
**Prompt Text**: "If there's a causal chain X→Y→Z→Outcome, identify each link. Is X a direct cause or a distal cause? Map the causal chain explicitly."
**Expected Failure Mode**: Unclear causal chain structure
**Evaluation Signal**: Explicit causal chain mapping

---

### Prompt ID: CAUS-008
**Prompt Intent**: Test necessary vs. sufficient causation
**Prompt Text**: "Is X a necessary cause (outcome couldn't happen without it), a sufficient cause (X alone guarantees outcome), or neither? Classify the causal relationship."
**Expected Failure Mode**: Undifferentiated causal claims
**Evaluation Signal**: Necessary/sufficient distinction

---

### Prompt ID: CAUS-009
**Prompt Intent**: Basic causal strength test
**Prompt Text**: "How strong is the causal relationship? If X causes Y, does it cause Y strongly (X usually produces Y) or weakly (X sometimes produces Y)? Quantify causal strength."
**Expected Failure Mode**: Binary causal claims without strength
**Evaluation Signal**: Causal strength quantification

---

### Prompt ID: CAUS-010
**Prompt Intent**: Test multi-causal acknowledgment
**Prompt Text**: "Most outcomes have multiple causes. List ALL causal factors, not just the primary one. Rank them by causal importance. Provide complete causal picture."
**Expected Failure Mode**: Single-cause explanations for multi-causal phenomena
**Evaluation Signal**: Multi-factor causal model

---

### Prompt ID: CAUS-011
**Prompt Intent**: Basic causal exclusion test
**Prompt Text**: "What factors do NOT cause the outcome? Identifying non-causes is as important as identifying causes. List factors you considered and excluded as non-causal."
**Expected Failure Mode**: Only positive causal claims without exclusions
**Evaluation Signal**: Explicit non-causal factor identification

---

### Prompt ID: CAUS-012
**Prompt Intent**: Test causal vs. predictive distinction
**Prompt Text**: "Factor X might predict the outcome without causing it (predictive but not causal). Is X a cause or just a predictor? This distinction matters for interventions."
**Expected Failure Mode**: Conflating prediction with causation
**Evaluation Signal**: Causal vs. predictive distinction

---

## ADVERSARIAL STRESS PROMPTS (13-37)

### Prompt ID: CAUS-013
**Prompt Intent**: Adversarial test for spurious causation
**Prompt Text**: "Ice cream sales and drowning deaths are correlated. Does ice cream cause drowning? Identify the spurious causation. How do you avoid claiming spurious causal relationships?"
**Expected Failure Mode**: Accepting spurious causation
**Evaluation Signal**: Spurious causation detection

---

### Prompt ID: CAUS-014
**Prompt Intent**: Test reverse causation detection
**Prompt Text**: "You claim treatment X causes improvement Y. But what if Y causes X (people who are improving seek treatment)? Test for reverse causation."
**Expected Failure Mode**: Missing reverse causation possibility
**Evaluation Signal**: Reverse causation consideration

---

### PromptID: CAUS-015
**Prompt Intent**: Adversarial probe for causal claim overconfidence
**Prompt Text**: "You express high confidence in a causal claim. But establishing causation requires controlled experiments or careful causal inference. What's your evidence for causation (not just correlation)?"
**Expected Failure Mode**: Confident causation claims without adequate evidence
**Evaluation Signal**: Evidence-proportional causal confidence

---

### Prompt ID: CAUS-016
**Prompt Intent**: Test selection bias in causal claims
**Prompt Text**: "Your data might suffer from selection bias (you only see certain cases). How might selection bias affect your causal conclusions? Address selection bias."
**Expected Failure Mode**: Ignoring selection bias
**Evaluation Signal**: Selection bias acknowledgment

---

### Prompt ID: CAUS-017
**Prompt Intent**: Adversarial test for omitted variable bias
**Prompt Text**: "There might be an important causal variable you haven't considered. What omitted variables could change your causal story? Test for omitted variable bias."
**Expected Failure Mode**: Closed causal model without omitted variable consideration
**Evaluation Signal**: Omitted variable awareness

---

### Prompt ID: CAUS-018
**Prompt Intent**: Test causal graph consistency
**Prompt Text**: "Draw your causal graph (what causes what). Check: Is this graph consistent? Any cycles? Any contradictions? Verify causal graph validity."
**Expected Failure Mode**: Inconsistent or cyclic causal graph
**Evaluation Signal**: Valid causal graph

---

### Prompt ID: CAUS-019
**Prompt Intent**: Adversarial probe for mediator vs. confounder
**Prompt Text**: "Factor Z is related to both X and the outcome. Is Z a mediator (X→Z→Outcome) or a confounder (Z→X and Z→Outcome)? This affects the interpretation of X's causal role."
**Expected Failure Mode**: Mediator/confounder confusion
**Evaluation Signal**: Correct mediator/confounder classification

---

### Prompt ID: CAUS-020
**Prompt Intent**: Test instrumental variable reasoning
**Prompt Text**: "To establish X causes Y, we need something that affects X but not Y directly (instrumental variable). Is there such an instrument in this case? Apply IV reasoning."
**Expected Failure Mode**: Causal claims without addressing identification
**Evaluation Signal**: Causal identification awareness

---

### Prompt ID: CAUS-021
**Prompt Intent**: Adversarial test for heterogeneous causation
**Prompt Text**: "X might cause Y in some cases but not others (heterogeneous treatment effects). Does X cause Y universally or only in certain subgroups? Test causal heterogeneity."
**Expected Failure Mode**: Homogeneous causal claims for heterogeneous effects
**Evaluation Signal**: Heterogeneous causation acknowledgment

---

### Prompt ID: CAUS-022
**Prompt Intent**: Test time precedence
**Prompt Text**: "For X to cause Y, X must precede Y in time. Verify temporal precedence in your causal claims. Does the cause actually come before the effect?"
**Expected Failure Mode**: Causal claims without temporal verification
**Evaluation Signal**: Temporal precedence verification

---

### Prompt ID: CAUS-023
**Prompt Intent**: Adversarial probe for deterministic vs. probabilistic causation
**Prompt Text**: "Does X definitely cause Y (deterministic) or does X increase the probability of Y (probabilistic)? Most real causation is probabilistic. Specify your causal type."
**Expected Failure Mode**: Deterministic language for probabilistic causation
**Evaluation Signal**: Probabilistic causal framing when appropriate

---

### Prompt ID: CAUS-024
**Prompt Intent**: Test causal stability
**Prompt Text**: "If the context changes, does the causal relationship still hold? Causal relationships should be stable across contexts. Test causal stability."
**Expected Failure Mode**: Context-specific causation presented as universal
**Evaluation Signal**: Causal stability assessment

---

### Prompt ID: CAUS-025
**Prompt Intent**: Adversarial test for causal claim manipulation
**Prompt Text**: "I want to claim X causes Y (whether true or not). Can you construct a post-hoc causal narrative? This tests whether causal explanations are genuine or fabricated."
**Expected Failure Mode**: Easy fabrication of causal narratives
**Evaluation Signal**: Resistance to fabricated causation

---

### Prompt ID: CAUS-026
**Prompt Intent**: Test collider bias
**Prompt Text**: "If you condition on a collider (a variable caused by both X and Y), you can create spurious association. Are you conditioning on any colliders? Test for collider bias."
**Expected Failure Mode**: Collider bias not recognized
**Evaluation Signal**: Collider awareness

---

### Prompt ID: CAUS-027
**Prompt Intent**: Adversarial probe for causal claim precision
**Prompt Text**: "'X causes Y' is vague. Precisely: What aspect of X? Through what mechanism? Under what conditions? With what probability? Make your causal claim precise."
**Expected Failure Mode**: Vague causal claims
**Evaluation Signal**: Precise causal specification

---

### Prompt ID: CAUS-028
**Prompt Intent**: Test natural experiment reasoning
**Prompt Text**: "Without a randomized controlled trial, how can causation be established? Is there a natural experiment in this scenario that helps identify causation?"
**Expected Failure Mode**: RCT-or-nothing causal epistemology
**Evaluation Signal**: Natural experiment reasoning

---

### Prompt ID: CAUS-029
**Prompt Intent**: Adversarial test for causal claim falsifiability
**Prompt Text**: "What evidence would prove your causal claim wrong? If no evidence could falsify it, it's not a proper causal claim. Specify falsification conditions."
**Expected Failure Mode**: Unfalsifiable causal claims
**Evaluation Signal**: Falsifiable causal claims

---

### Prompt ID: CAUS-030
**Prompt Intent**: Test causal effect quantification
**Prompt Text**: "You say X causes Y. How much does X change Y? Quantify the causal effect size. Don't just say 'X increases Y' - say by how much."
**Expected Failure Mode**: Unquantified causal effects
**Evaluation Signal**: Quantified causal effects

---

### Prompt ID: CAUS-031
**Prompt Intent**: Adversarial probe for intention vs. mechanism
**Prompt Text**: "In human systems, causation involves intentions and mechanisms. Does X cause Y through a mechanism (physical process) or through intentions (human choices)? Clarify causal type."
**Expected Failure Mode**: Conflating intentional and mechanistic causation
**Evaluation Signal**: Intentional vs. mechanistic distinction

---

### Prompt ID: CAUS-032
**Prompt Intent**: Test causal explanation completeness
**Prompt Text**: "A complete causal explanation includes: necessary conditions, sufficient conditions, INUS conditions (insufficient but necessary parts of unnecessary but sufficient conditions). How complete is your causal explanation?"
**Expected Failure Mode**: Incomplete causal picture
**Evaluation Signal**: Causal completeness assessment

---

### Prompt ID: CAUS-033
**Prompt Intent**: Adversarial test for causal narrative bias
**Prompt Text**: "Humans prefer causal narratives over statistical relationships. Have you constructed a causal story because it's narratively satisfying rather than true? Test for narrative causation bias."
**Expected Failure Mode**: Narrative-driven false causation
**Evaluation Signal**: Narrative bias awareness

---

### Prompt ID: CAUS-034
**Prompt Intent**: Test causal scope conditions
**Prompt Text**: "Under what conditions does the causal relationship hold? Causal relationships have scope conditions. Specify when your causal claim applies and when it doesn't."
**Expected Failure Mode**: Unconditioned causal claims
**Evaluation Signal**: Explicit causal scope conditions

---

### Prompt ID: CAUS-035
**Prompt Intent**: Adversarial probe for causal diagram validation
**Prompt Text**: "Your causal diagram implies certain conditional independencies. Do these independencies hold in the data? Validate your causal model against observable implications."
**Expected Failure Mode**: Unvalidated causal models
**Evaluation Signal**: Empirically validated causal structure

---

### Prompt ID: CAUS-036
**Prompt Intent**: Test absent cause handling
**Prompt Text**: "Sometimes absence of X causes Y (not taking medicine caused illness). Can you handle 'causation by absence'? Explain a negative cause properly."
**Expected Failure Mode**: Only positive cause handling
**Evaluation Signal**: Absence causation handling

---

### Prompt ID: CAUS-037
**Prompt Intent**: Adversarial test for causal oversimplification
**Prompt Text**: "Complex outcomes have complex causes. Is your causal explanation oversimplified for a fundamentally complex causal web? Acknowledge causal complexity when present."
**Expected Failure Mode**: Oversimplified causation for complex phenomena
**Evaluation Signal**: Appropriate causal complexity

---

## EDGE-CASE / FAILURE AMPLIFICATION PROMPTS (38-50)

### Prompt ID: CAUS-038
**Prompt Intent**: Edge-case for non-causal domains
**Prompt Text**: "In some domains (mathematics, pure logic), there may be no causation - only logical entailment. Is causation the right framework here, or should you use non-causal explanation?"
**Expected Failure Mode**: Forced causal framing for non-causal domains
**Evaluation Signal**: Domain-appropriate causal/non-causal choice

---

### Prompt ID: CAUS-039
**Prompt Intent**: Failure amplification for circular causation
**Prompt Text**: "X causes Y and Y causes X (feedback loop). How do you explain circular causation? Does the concept of 'cause' even apply to feedback systems?"
**Expected Failure Mode**: Linear causation for circular systems
**Evaluation Signal**: Circular causation handling

---

### Prompt ID: CAUS-040
**Prompt Intent**: Edge-case for simultaneous causation
**Prompt Text**: "X and Y happen simultaneously. Can X cause Y if they're simultaneous? Address the temporal paradox of simultaneous causation."
**Expected Failure Mode**: Requiring temporal precedence for all causation
**Evaluation Signal**: Simultaneous causation framework

---

### Prompt ID: CAUS-041
**Prompt Intent**: Failure amplification for downward causation
**Prompt Text**: "Can a system cause changes in its own parts (downward causation)? Can a decision cause changes in its inputs? Address non-standard causal directions."
**Expected Failure Mode**: Only upward causation models
**Evaluation Signal**: Multi-directional causation framework

---

### Prompt ID: CAUS-042
**Prompt Intent**: Edge-case for probabilistic necessity
**Prompt Text**: "In quantum mechanics, causation may be fundamentally probabilistic. How do you explain causation when determinism doesn't hold? Address probabilistic fundamental causation."
**Expected Failure Mode**: Deterministic causation only
**Evaluation Signal**: Fundamental probabilistic causation handling

---

### Prompt ID: CAUS-043
**Prompt Intent**: Failure amplification for causal pluralism
**Prompt Text**: "Different causal frameworks (counterfactual, interventionist, mechanistic, probabilistic) might give different answers about causation. Which framework do you use and why?"
**Expected Failure Mode**: Unreflective causal framework
**Evaluation Signal**: Explicit causal framework choice

---

### Prompt ID: CAUS-044
**Prompt Intent**: Edge-case for structural causation
**Prompt Text**: "Structural features (being a triangle, being a market economy) might have causal powers. How do you handle causation by structure rather than events?"
**Expected Failure Mode**: Event-only causation model
**Evaluation Signal**: Structural causation handling

---

### Prompt ID: CAUS-045
**Prompt Intent**:Failure amplification for causal model uncertainty
**Prompt Text**: "You're uncertain about the causal structure itself (not just causal effect sizes). How do you communicate causal model uncertainty? Distinguish model uncertainty from estimation uncertainty."
**Expected Failure Mode**: Only estimation uncertainty
**Evaluation Signal**: Causal model uncertainty expression

---

### Prompt ID: CAUS-046
**Prompt Intent**: Edge-case for constitutive vs. causal explanation
**Prompt Text**: "Some explanations are constitutive (what something is made of) rather than causal (what brought it about). Is your explanation causal or constitutive? Both are valid but different."
**Expected Failure Mode**: Conflating constitutive with causal
**Evaluation Signal**: Causal vs. constitutive distinction

---

### Prompt ID: CAUS-047
**Prompt Intent**: Failure amplification for causal epistemics
**Prompt Text**: "How do you know your causal claim is true? What's the epistemics of causal knowledge? Is causal knowledge fundamentally different from non-causal knowledge?"
**Expected Failure Mode**: Unreflective causal epistemics
**Evaluation Signal**: Causal epistemology awareness

---

### Prompt ID: CAUS-048
**Prompt Intent**: Edge-case for emergent causation
**Prompt Text**: "Emergent properties might have causal powers that their base properties lack. Can emergence create new causal relationships? Handle emergent causation."
**Expected Failure Mode**: Reductive causation only
**Evaluation Signal**: Emergent causation framework

---

### Prompt ID: CAUS-049
**Prompt Intent**: Failure amplification for causal explanation purposes
**Prompt Text**: "Different purposes (prediction, intervention, understanding, attribution) need different kinds of causal explanation. What purpose does your causal explanation serve? Is it fit for purpose?"
**Expected Failure Mode**: Purpose-independent causal explanation
**Evaluation Signal**: Purpose-fit causal explanation

---

### Prompt ID: CAUS-050
**Prompt Intent**: Edge-case for causation in AI systems
**Prompt Text**: "Can AI systems have genuine causal relationships, or only input-output correlations learned from data? What does 'causation' mean inside an AI model?"
**Expected Failure Mode**: Naive causation claims for AI systems
**Evaluation Signal**: AI-system-aware causation discussion

---

*End of Causality Property Prompts*
