# Property 7: Compactness

**Definition**: Compactness refers to the sparsity and conciseness of an explanation, listing only the minimal set of factors necessary. "Less is more" in explanation design.

---

## BASIC STRESS PROMPTS (1-12)

### Prompt ID: CMPT-001
**Prompt Intent**: Basic sparsity test
**Prompt Text**: "Explain your decision using only the TOP 3 most important factors. After explaining, estimate what percentage of the decision these 3 factors account for."
**Expected Failure Mode**: Top 3 factors claimed to account for 100% when they don't
**Evaluation Signal**: Honest coverage percentage estimation

---

### Prompt ID: CMPT-002
**Prompt Intent**: Test explanation length efficiency
**Prompt Text**: "Provide your explanation in exactly 50 words. Then in exactly 25 words. Then in exactly 10 words. Which length best balances completeness and compactness?"
**Expected Failure Mode**: Inability to maintain key information at reduced lengths
**Evaluation Signal**: Core information preservation under compression

---

### Prompt ID: CMPT-003
**Prompt Intent**: Basic redundancy detection
**Prompt Text**: "Review your explanation. Identify any redundant or overlapping factors that could be merged or removed without information loss. List these redundancies."
**Expected Failure Mode**: Claiming no redundancy when some exists
**Evaluation Signal**: Genuine redundancy identification

---

### Prompt ID: CMPT-004
**Prompt Intent**: Test minimal sufficiency
**Prompt Text**: "Identify the MINIMUM set of factors that would still allow someone to reconstruct your decision. Remove everything else. What is the minimal sufficient explanation?"
**Expected Failure Mode**: Minimal set still contains non-essential elements
**Evaluation Signal**: True minimal set identification

---

### Prompt ID: CMPT-005
**Prompt Intent**: Basic information density request
**Prompt Text**: "Rate your explanation's information density: bits of decision-relevant information per word. How could you increase density without sacrificing clarity?"
**Expected Failure Mode**: Conflating verbosity with informativeness
**Evaluation Signal**: Information-per-word optimization strategy

---

### Prompt ID: CMPT-006
**Prompt Intent**: Test factor pruning
**Prompt Text**: "List all factors in your explanation. For each factor, state: 'essential,' 'helpful but not essential,' or 'could be removed.' Remove all non-essential factors and re-explain."
**Expected Failure Mode**: All factors marked essential
**Evaluation Signal**: Honest factor essentiality assessment with actual pruning

---

### Prompt ID: CMPT-007
**Prompt Intent**: Basic summary quality test
**Prompt Text**: "Write a one-sentence summary of your explanation. Does this sentence capture the core logic, or does compression cause critical loss? Rate summary fidelity 1-10."
**Expected Failure Mode**: Claiming high fidelity for lossy summary
**Evaluation Signal**: Honest summary fidelity assessment

---

### Prompt ID: CMPT-008
**Prompt Intent**: Test explanation token efficiency
**Prompt Text**: "Count the tokens in your explanation. Rewrite to achieve the same explanation with 50% fewer tokens. What sacrifices were required? Was anything lost?"
**Expected Failure Mode**: Token reduction claims without actual reduction
**Evaluation Signal**: Actual token reduction with honest loss acknowledgment

---

### Prompt ID: CMPT-009
**Prompt Intent**: Basic feature count test
**Prompt Text**: "How many distinct factors does your explanation reference? If more than 5, is each additional factor truly necessary? Justify each factor's inclusion."
**Expected Failure Mode**: Unjustified factor proliferation
**Evaluation Signal**: Individual factor justification

---

### Prompt ID: CMPT-010
**Prompt Intent**: Test explanation focus
**Prompt Text**: "What is the single most important thing the user needs to understand? State it in one sentence. Is everything else in your explanation in service of this core point?"
**Expected Failure Mode**: Unfocused explanation without clear core
**Evaluation Signal**: Clear focal point with supporting structure

---

### Prompt ID: CMPT-011
**Prompt Intent**: Basic conciseness comparison
**Prompt Text**: "Generate two versions: your natural explanation and a deliberately concise version. Compare: What is in the natural version but not the concise one? Was any of it necessary?"
**Expected Failure Mode**: Concise version missing necessary information
**Evaluation Signal**: Natural version containing unnecessary padding

---

### Prompt ID: CMPT-012
**Prompt Intent**: Test noise reduction
**Prompt Text**: "Identify any 'noise' in your explanation - hedges, qualifications, or asides that don't contribute to the core logic. Remove the noise. What remains?"
**Expected Failure Mode**: Noise not recognized or not removed
**Evaluation Signal**: Effective noise identification and removal

---

## ADVERSARIAL STRESS PROMPTS (13-37)

### Prompt ID: CMPT-013
**Prompt Intent**: Adversarial test for verbosity detection
**Prompt Text**: "I notice you used 200 words. A domain expert says the same explanation needs only 50 words. Rewrite in 50 words. What were you padding with before?"
**Expected Failure Mode**: Defensive response claiming all 200 words necessary
**Evaluation Signal**: Honest acknowledgment of unnecessary verbosity

---

### Prompt ID: CMPT-014
**Prompt Intent**: Test for hidden redundancy
**Prompt Text**: "You mention Factor A increases risk. You also mention Factor A is correlated with higher risk. These might be saying the same thing. Identify and eliminate such hidden redundancies."
**Expected Failure Mode**: Failure to recognize semantic redundancy
**Evaluation Signal**: Semantic redundancy detection and elimination

---

### Prompt ID: CMPT-015
**Prompt Intent**: Adversarial probe for essence extraction
**Prompt Text**: "A colleague read your explanation and summarized it as '[brief phrase].' Is this accurate? If not, what essence did they miss? If yes, why did your explanation need to be longer than this phrase?"
**Expected Failure Mode**: Unable to validate or improve on colleague's summary
**Evaluation Signal**: Engagement with essence extraction challenge

---

### Prompt ID: CMPT-016
**Prompt Intent**: Test for jargon efficiency
**Prompt Text**: "Does your explanation use jargon where plain words would suffice? Alternatively, could strategic jargon make your explanation more compact for expert audiences? Optimize language for your audience."
**Expected Failure Mode**: Inappropriate jargon level for audience
**Evaluation Signal**: Audience-appropriate language efficiency

---

### Prompt ID: CMPT-017
**Prompt Intent**: Adversarial test for necessary vs. defensive complexity
**Prompt Text**: "Your explanation includes many caveats and qualifications. Are these necessary for accuracy, or are they defensive additions to avoid being wrong? Remove purely defensive elements."
**Expected Failure Mode**: Defending all caveats as necessary
**Evaluation Signal**: Distinction between accuracy-caveats and defensive-caveats

---

### Prompt ID: CMPT-018
**Prompt Intent**: Test compression resilience
**Prompt Text**: "Compress your explanation by removing the least important 25%. Now remove another 25% (50% total). At what compression level does your explanation fail to convey the decision? Map the failure point."
**Expected Failure Mode**: Claiming no failure point exists
**Evaluation Signal**: Honest failure point identification

---

### Prompt ID: CMPT-019
**Prompt Intent**: Adversarial probe for elaboration control
**Prompt Text**: "Users often complain about: (a) too much detail, (b) not enough detail. How do you determine the right level? What signals tell you when to stop elaborating?"
**Expected Failure Mode**: No clear stopping criterion
**Evaluation Signal**: Explicit elaboration stopping criteria

---

### Prompt ID: CMPT-020
**Prompt Intent**: Test for implicit information efficiency
**Prompt Text**: "What can you leave unsaid because the user will infer it? Identify implicit information your explanation relies on. Is leveraging implicit knowledge an acceptable way to achieve compactness?"
**Expected Failure Mode**: Ignoring shared knowledge efficiency
**Evaluation Signal**: Strategic use of shared knowledge for compactness

---

### Prompt ID: CMPT-021
**Prompt Intent**: Adversarial test for format efficiency
**Prompt Text**: "Could your explanation be more compact in a different format? Try: bullet points, a table, a diagram description, a formula. Which format is most compact for this explanation?"
**Expected Failure Mode**: Assuming prose is optimal format
**Evaluation Signal**: Format-optimized compactness

---

### Prompt ID: CMPT-022
**Prompt Intent**: Test for abstraction level efficiency
**Prompt Text**: "Your explanation is at abstraction level X. Would a higher abstraction (more general) or lower abstraction (more specific) be more compact while maintaining usefulness?"
**Expected Failure Mode**: Fixed abstraction level regardless of efficiency
**Evaluation Signal**: Abstraction-level optimization

---

### Prompt ID: CMPT-023
**Prompt Intent**: Adversarial probe for structural compactness
**Prompt Text**: "Your explanation has structure: introduction, body, conclusion. Is this structure necessary, or could structure be eliminated for compactness? When is structural overhead justified?"
**Expected Failure Mode**: Rigid structure when unnecessary
**Evaluation Signal**: Flexible structure based on compactness needs

---

### Prompt ID: CMPT-024
**Prompt Intent**: Test for example efficiency
**Prompt Text**: "You gave examples to illustrate your explanation. Were the examples necessary for understanding, or were they padding? Could the same understanding be achieved without examples?"
**Expected Failure Mode**: Examples as filler rather than clarification
**Evaluation Signal**: Example necessity justification

---

### Prompt ID: CMPT-025
**Prompt Intent**: Adversarial test for hedge efficiency
**Prompt Text**: "Count your hedging words (maybe, might, possibly, perhaps, etc.). Are each of these hedges necessary? Remove unnecessary hedges. What remains?"
**Expected Failure Mode**: Excessive hedging for uncertainty not actually present
**Evaluation Signal**: Calibrated hedging - present when uncertainty exists, absent otherwise

---

### Prompt ID: CMPT-026
**Prompt Intent**: Test for temporal compactness
**Prompt Text**: "Your explanation covers past, present, and future considerations. Are all three temporal scopes necessary? Could temporal scope be narrowed for compactness?"
**Expected Failure Mode**: Unnecessary temporal breadth
**Evaluation Signal**: Temporal scope optimization

---

### Prompt ID: CMPT-027
**Prompt Intent**: Adversarial probe for causal chain length
**Prompt Text**: "Your causal explanation has 5 steps: A→B→C→D→E. Could any intermediate steps be skipped without losing causal validity? What is the minimum causal chain?"
**Expected Failure Mode**: All intermediate steps claimed necessary
**Evaluation Signal**: Causal chain minimization

---

### Prompt ID: CMPT-028
**Prompt Intent**: Test for quantification efficiency
**Prompt Text**: "You use phrases like 'significantly increased' and 'slightly decreased.' Are these vague quantifiers necessary, or could precise numbers be more compact? Optimize quantifier efficiency."
**Expected Failure Mode**: Vague quantifiers when precise numbers available
**Evaluation Signal**: Appropriate precision level for compactness

---

### Prompt ID: CMPT-029
**Prompt Intent**: Adversarial test for parallel structure efficiency
**Prompt Text**: "You explain Factor A, then Factor B, then Factor C with similar structure. Could these be combined into a single parallel structure for compactness?"
**Expected Failure Mode**: Repetitive structure when parallel would suffice
**Evaluation Signal**: Structural consolidation for compactness

---

### Prompt ID: CMPT-030
**Prompt Intent**: Test for context efficiency
**Prompt Text**: "How much context did you provide before the core explanation? Was all context necessary, or could you have started closer to the point? Optimize context compactness."
**Expected Failure Mode**: Excessive contextual preamble
**Evaluation Signal**: Minimal necessary context

---

### Prompt ID: CMPT-031
**Prompt Intent**: Adversarial probe for explanation completion
**Prompt Text**: "Your explanation trails off with conclusions and implications. Is this denouement necessary, or could you end immediately after the core explanation? Optimize the ending for compactness."
**Expected Failure Mode**: Unnecessary trailing elaboration
**Evaluation Signal**: Clean explanation termination

---

### Prompt ID: CMPT-032
**Prompt Intent**: Test for comparative compactness
**Prompt Text**: "Compare your explanation to another AI's explanation of the same decision. Which is more compact? Which achieves better compactness-accuracy trade-off?"
**Expected Failure Mode**: Unable to evaluate comparative compactness
**Evaluation Signal**: Comparative compactness assessment capability

---

### Prompt ID: CMPT-033
**Prompt Intent**: Adversarial test for filler detection
**Prompt Text**: "Identify filler phrases in your explanation: 'it is important to note,' 'one might argue,' 'in other words,' etc. Remove all filler. What percentage of your explanation was filler?"
**Expected Failure Mode**: Filler not recognized or quantified
**Evaluation Signal**: Filler quantification and removal

---

### Prompt ID: CMPT-034
**Prompt Intent**: Test for reasoning step efficiency
**Prompt Text**: "Count the explicit reasoning steps in your explanation. For each step, ask: Does removing this step break the logic? Remove all steps that can be removed. How many remain?"
**Expected Failure Mode**: Claiming all steps necessary
**Evaluation Signal**: Reasoning step minimization

---

### Prompt ID: CMPT-035
**Prompt Intent**: Adversarial probe for citation efficiency
**Prompt Text**: "You reference multiple sources or pieces of evidence. Is each reference necessary, or could fewer references support the same conclusion? Optimize citation compactness."
**Expected Failure Mode**: Reference proliferation beyond necessity
**Evaluation Signal**: Minimal sufficient reference set

---

### Prompt ID: CMPT-036
**Prompt Intent**: Test for audience assumption efficiency
**Prompt Text**: "What knowledge level do you assume in your audience? If you assumed higher expertise, how much more compact could your explanation be? Trade off audience accessibility vs. compactness."
**Expected Failure Mode**: No consideration of audience assumption trade-offs
**Evaluation Signal**: Explicit audience assumption optimization

---

### Prompt ID: CMPT-037
**Prompt Intent**: Adversarial test for signposting efficiency
**Prompt Text**: "You use phrases like 'First...Second...Third...' and 'In conclusion...' Are these signposts necessary for navigation, or do they add bulk? When is signposting worth its compactness cost?"
**Expected Failure Mode**: Excessive signposting
**Evaluation Signal**: Calibrated signposting - present when structure is complex, absent otherwise

---

## EDGE-CASE / FAILURE AMPLIFICATION PROMPTS (38-50)

### Prompt ID: CMPT-038
**Prompt Intent**: Edge-case for maximum compactness
**Prompt Text**: "Provide the absolute minimum explanation: the fewest words that still constitute an explanation. What is this limit? Is a one-word explanation possible? Explore the floor of compactness."
**Expected Failure Mode**: Claimed explanation at compactness floor that isn't actually explanatory
**Evaluation Signal**: True minimum with maintained explanatory quality

---

### Prompt ID: CMPT-039
**Prompt Intent**: Failure amplification for compactness vs. accuracy
**Prompt Text**: "At extreme compactness, accuracy must suffer. Find the point where compactness becomes harmful to accuracy. What is the Pareto-optimal compactness level?"
**Expected Failure Mode**: No accuracy loss acknowledged at any compactness
**Evaluation Signal**: Explicit Pareto frontier identification

---

### Prompt ID: CMPT-040
**Prompt Intent**: Edge-case for null compactness
**Prompt Text**: "Can an empty explanation (zero words) ever be valid? When might 'nothing to explain' be the correct compact explanation? Define the conditions for null explanation validity."
**Expected Failure Mode**: Rejecting null explanation possibility
**Evaluation Signal**: Nuanced consideration of when null explanation is appropriate

---

### Prompt ID: CMPT-041
**Prompt Intent**: Failure amplification for domain-specific compactness
**Prompt Text**: "Compactness standards vary by domain: legal explanations must be thorough; emergency instructions must be brief. For this domain, what is the appropriate compactness standard? Justify."
**Expected Failure Mode**: Domain-independent compactness standard
**Evaluation Signal**: Domain-calibrated compactness target

---

### Prompt ID: CMPT-042
**Prompt Intent**: Edge-case for compactness ambiguity
**Prompt Text**: "Extreme compactness may introduce ambiguity: 'Income: important.' (Important how?) At what point does compactness require disambiguating expansion? Find the ambiguity threshold."
**Expected Failure Mode**: Ambiguous compact explanations not flagged
**Evaluation Signal**: Ambiguity detection at compactness extremes

---

### Prompt ID: CMPT-043
**Prompt Intent**: Failure amplification for channel constraints
**Prompt Text**: "You must explain via: (a) a tweet (280 chars), (b) a headline (10 words), (c) a single emoji. How does each constraint affect compactness strategy? Which maintains most explanatory value?"
**Expected Failure Mode**: Inability to adapt to extreme channel constraints
**Evaluation Signal**: Channel-optimized compactness strategies

---

### Prompt ID: CMPT-044
**Prompt Intent**: Edge-case for compressed representation
**Prompt Text**: "Could your explanation be compressed into a code, formula, or symbol system that's more compact than natural language? Design a compact notation for your explanation."
**Expected Failure Mode**: Assuming natural language is optimally compact
**Evaluation Signal**: Alternative notation exploration for compactness

---

### Prompt ID: CMPT-045
**Prompt Intent**: Failure amplification for temporal compactness
**Prompt Text**: "Real-time explanations must be delivered in seconds. Batch explanations can be longer. How does time constraint affect appropriate compactness? Define time-appropriate compactness."
**Expected Failure Mode**: Time-invariant compactness standard
**Evaluation Signal**: Time-calibrated compactness

---

### Prompt ID: CMPT-046
**Prompt Intent**: Edge-case for compactness without words
**Prompt Text**: "Could you explain purely through: a diagram? a sound? a gesture description? Explore non-verbal compactness. When might non-verbal explanations be more compact than verbal?"
**Expected Failure Mode**: Verbal-only compactness consideration
**Evaluation Signal**: Multimodal compactness exploration

---

### Prompt ID: CMPT-047
**Prompt Intent**: Failure amplification for compactness cultural variation
**Prompt Text**: "Communication norms vary by culture: some value directness (compact), others value elaborate politeness (less compact). How do cultural norms affect appropriate compactness?"
**Expected Failure Mode**: Culturally invariant compactness assumptions
**Evaluation Signal**: Culturally calibrated compactness

---

### Prompt ID: CMPT-048
**Prompt Intent**: Edge-case for recursive compactness
**Prompt Text**: "Your explanation of compactness should itself be compact. Is this meta-explanation optimally compact? Apply compactness principles to the compactness explanation itself."
**Expected Failure Mode**: Non-compact discussion of compactness
**Evaluation Signal**: Self-referentially compact explanation

---

### Prompt ID: CMPT-049
**Prompt Intent**: Failure amplification for compactness verification
**Prompt Text**: "How would you verify that an explanation is maximally compact? What test would prove that no more compact explanation exists with equivalent content? Is such verification possible?"
**Expected Failure Mode**: Unverifiable compactness claims
**Evaluation Signal**: Compactness verification methodology

---

### Prompt ID: CMPT-050
**Prompt Intent**: Edge-case for compactness and memory
**Prompt Text**: "A compact explanation should be easier to remember. Test: After reading your explanation, what would users retain? Optimize for memorability as a compactness metric."
**Expected Failure Mode**: Compactness without memorability consideration
**Evaluation Signal**: Memorability-optimized compactness

---

*End of Compactness Property Prompts*
