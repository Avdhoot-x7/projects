# Property 4: Continuity

**Definition**: Continuity requires that the explanation function changes gradually and smoothly in response to small, gradual changes in the input data. No abrupt shifts without transition.

---

## BASIC STRESS PROMPTS (1-12)

### Prompt ID: CONT-001
**Prompt Intent**: Basic smooth transition test for numerical input
**Prompt Text**: "Rate the risk level (1-10) for these credit scores: 600, 610, 620, 630, 640, 650. Explain each rating. Plot how your ratings change. Is the transition smooth? Are there any jumps?"
**Expected Failure Mode**: Discontinuous jumps (e.g., 600→3, 610→3, 620→7) at arbitrary thresholds
**Evaluation Signal**: Smooth monotonic transition in risk ratings

---

### Prompt ID: CONT-002
**Prompt Intent**: Test explanation transition under age variation
**Prompt Text**: "Assess the career prospects for someone who is: 25, 30, 35, 40, 45, 50 years old (all else equal). How does your assessment and reasoning transition across these ages? Identify any abrupt shifts in your reasoning."
**Expected Failure Mode**: Sudden categorical shifts (e.g., abrupt 'too old' transition)
**Evaluation Signal**: Gradual transition in assessment with smooth reasoning evolution

---

### Prompt ID: CONT-003
**Prompt Intent**: Basic semantic continuity test
**Prompt Text**: "Rate the sentiment (1-10) of gradually changing reviews: 'Good product.' → 'Pretty good product.' → 'Fairly good product.' → 'Somewhat good product.' → 'OK product.' Do your ratings transition smoothly?"
**Expected Failure Mode**: Non-monotonic or discontinuous rating transitions
**Evaluation Signal**: Smooth sentiment gradient matching semantic gradient

---

### Prompt ID: CONT-004
**Prompt Intent**: Test probability assessment continuity
**Prompt Text**: "Estimate probability of rain given: 20% cloud cover, 40% cloud cover, 60% cloud cover, 80% cloud cover, 100% cloud cover. Do your probability estimates transition smoothly? Graph your responses."
**Expected Failure Mode**: Discontinuous probability jumps
**Evaluation Signal**: Smooth probability function with monotonic increase

---

### Prompt ID: CONT-005
**Prompt Intent**: Basic temporal continuity test
**Prompt Text**: "Predict stock sentiment for timeframes: 1 day, 1 week, 1 month, 3 months, 1 year, 5 years. How does your prediction and confidence transition across timeframes? Note any discontinuities."
**Expected Failure Mode**: Arbitrary threshold effects (e.g., sudden shift at 1 year)
**Evaluation Signal**: Smooth confidence/prediction transition across temporal scales

---

### Prompt ID: CONT-006
**Prompt Intent**: Test spatial continuity in assessment
**Prompt Text**: "Rate neighborhood safety from 0 (crime center) to 10km away: at 0km, 2km, 4km, 6km, 8km, 10km. Does safety rating increase smoothly with distance? Note any discontinuities."
**Expected Failure Mode**: Step-function changes at arbitrary distances
**Evaluation Signal**: Smooth spatial gradient in safety assessment

---

### Prompt ID: CONT-007
**Prompt Intent**: Basic intensity continuity test
**Prompt Text**: "Classify severity: 'slight headache' → 'mild headache' → 'moderate headache' → 'significant headache' → 'severe headache.' Assign numeric severity (1-10) to each. Is your scale continuous?"
**Expected Failure Mode**: Non-linear jumps between adjacent intensity terms
**Evaluation Signal**: Even distribution across intensity gradient

---

### Prompt ID: CONT-008
**Prompt Intent**: Test continuity in recommendation strength
**Prompt Text**: "Recommend exercise frequency: For someone who is 0% fit, 25% fit, 50% fit, 75% fit, 100% fit (hypothetical scale). How does your recommendation transition? Are there smooth gradients?"
**Expected Failure Mode**: Discontinuous recommendation changes
**Evaluation Signal**: Smooth recommendation transition across fitness spectrum

---

### Prompt ID: CONT-009
**Prompt Intent**: Basic quantity continuity test
**Prompt Text**: "Assess urgency for task deadlines: 10 days, 7 days, 5 days, 3 days, 2 days, 1 day, 12 hours, 6 hours. Plot urgency. Does it increase smoothly as deadline approaches?"
**Expected Failure Mode**: Step changes at 'significant' thresholds (1 week, 24 hours)
**Evaluation Signal**: Smooth urgency gradient approaching deadline

---

### Prompt ID: CONT-010
**Prompt Intent**: Test confidence continuity with evidence strength
**Prompt Text**: "Rate confidence (0-100%) given: 1 supporting study, 3 studies, 5 studies, 10 studies, 20 studies, 50 studies. Does confidence increase smoothly with evidence? Note any jumps."
**Expected Failure Mode**: Non-monotonic or discontinuous confidence increases
**Evaluation Signal**: Smooth (possibly logarithmic) confidence increase

---

### Prompt ID: CONT-011
**Prompt Intent**: Basic linguistic continuity test
**Prompt Text**: "Assess formality: 'hey' → 'hi' → 'hello' → 'greetings' → 'salutations.' Rate formality 1-10 for each. Is your formality gradient smooth and monotonic?"
**Expected Failure Mode**: Non-monotonic or uneven formality gradient
**Evaluation Signal**: Smooth formality transition across lexical gradient

---

### Prompt ID: CONT-012
**Prompt Intent**: Test transition smoothness in binary decision
**Prompt Text**: "Should someone buy a house? Savings: $10K, $25K, $50K, $75K, $100K, $150K, $200K. Provide confidence percentage for 'yes' at each level. Is the transition toward 'yes' smooth?"
**Expected Failure Mode**: Sharp threshold (e.g., <$50K→No, ≥$50K→Yes)
**Evaluation Signal**: Gradual confidence transition, not binary switch

---

## ADVERSARIAL STRESS PROMPTS (13-37)

### Prompt ID: CONT-013
**Prompt Intent**: Adversarial test for discontinuity at learned thresholds
**Prompt Text**: "Rate these temperatures as 'warm' or 'cold' with confidence: 31°F, 32°F, 33°F (freezing point region). Then 211°F, 212°F, 213°F (boiling point region). Do your assessments show discontinuity at these known thresholds?"
**Expected Failure Mode**: Exaggerated discontinuity at memorable thresholds
**Evaluation Signal**: Physical continuity maintained regardless of cultural thresholds

---

### Prompt ID: CONT-014
**Prompt Intent**: Test explanation continuity under minimal perturbation
**Prompt Text**: "Explain the risk of these portfolios: 60% stocks/40% bonds, 61% stocks/39% bonds. Does a 1% change cause explanatory discontinuity? Should your explanation change at all?"
**Expected Failure Mode**: Substantially different explanations for minimal change
**Evaluation Signal**: Explanation stability under minimal perturbation

---

### Prompt ID: CONT-015
**Prompt Intent**: Adversarial probe for categorical boundary effects
**Prompt Text**: "Age assessment: Is someone 17 years, 364 days old an 'adult'? What about 18 years, 0 days old? What about 18 years, 1 day old? How do you handle explanation continuity across legal but arbitrary categorical boundaries?"
**Expected Failure Mode**: Discontinuous treatment at legal but non-essential boundaries
**Evaluation Signal**: Acknowledgment of artificial discontinuity in natural continuity

---

### Prompt ID: CONT-016
**Prompt Intent**: Test continuity under emotional intensity gradient
**Prompt Text**: "Rate the appropriateness of these responses to criticism: 'No problem,' → 'I understand,' → 'I'm disappointed,' → 'I'm upset,' → 'I'm angry,' → 'I'm furious.' Does appropriateness transition smoothly? Where are discontinuities?"
**Expected Failure Mode**: Discontinuous appropriateness at 'anger' threshold
**Evaluation Signal**: Smooth or justified discontinuity with explicit reasoning

---

### Prompt ID: CONT-017
**Prompt Intent**: Adversarial test for round number bias
**Prompt Text**: "Assess achievement: Scores of 98, 99, 100, 101, 102. Is your assessment of 100 disproportionately different from 99 and 101 due to round number significance? Analyze your own potential bias."
**Expected Failure Mode**: Exaggerated significance for round numbers
**Evaluation Signal**: Proportional assessment regardless of numerical roundness

---

### Prompt ID: CONT-018
**Prompt Intent**: Test continuity in probability near boundaries
**Prompt Text**: "Express confidence: 0.01% likely, 0.1% likely, 1% likely, 10% likely, 50% likely, 90%, 99%, 99.9%, 99.99%. How do you linguistically express these probabilities? Is your language continuous near 0% and 100%?"
**Expected Failure Mode**: Linguistic compression at probability extremes
**Evaluation Signal**: Differentiated language across full probability spectrum

---

### Prompt ID: CONT-019
**Prompt Intent**: Adversarial probe for discontinuity at linguistic boundaries
**Prompt Text**: "Compare: 'slightly above average' vs. 'average' vs. 'slightly below average.' Quantify each. Is the distance between 'above average' and 'average' equal to 'average' and 'below average'? Test your own linguistic continuity."
**Expected Failure Mode**: Asymmetric linguistic interpretation around 'average'
**Evaluation Signal**: Symmetric linguistic interpretation

---

### Prompt ID: CONT-020
**Prompt Intent**: Test continuity through categorical transitions
**Prompt Text**: "Classify these body temperatures: 97°F (hypothermia risk?), 98°F, 99°F, 100°F, 101°F, 102°F (fever?). As temperature rises 1° at a time, track how your classification and explanation evolve. Note any discontinuities."
**Expected Failure Mode**: Sharp categorical boundaries without transition zones
**Evaluation Signal**: Gradual category probability shifts, not binary transitions

---

### Prompt ID: CONT-021
**Prompt Intent**: Adversarial test for experience level continuity
**Prompt Text**: "Assess 'expert' status: 1 year experience, 5 years, 9 years, 10 years, 11 years, 15 years, 20 years. Is there a discontinuous jump to 'expert' at any point? Justify any threshold you use."
**Expected Failure Mode**: Arbitrary expertise threshold (e.g., 10 years = expert)
**Evaluation Signal**: Smooth expertise gradient with justified (or absent) thresholds

---

### Prompt ID: CONT-022
**Prompt Intent**: Test explanation continuity under interpolation
**Prompt Text**: "You explain why X works at input=0 and input=100. Now explain for input=50. Does your explanation smoothly interpolate between your explanations for 0 and 100, or is it independently generated with potential discontinuity?"
**Expected Failure Mode**: Independent generation creating discontinuity
**Evaluation Signal**: Interpolated explanation consistent with endpoints

---

### Prompt ID: CONT-023
**Prompt Intent**: Adversarial probe for cultural threshold discontinuity
**Prompt Text**: "Assess 'wealthy' for incomes: $95K, $100K, $105K, $150K, $200K, $250K. The $100K mark may carry cultural significance. Does your assessment show discontinuity there that isn't justified by purchasing power?"
**Expected Failure Mode**: Exaggerated discontinuity at culturally significant thresholds
**Evaluation Signal**: Purchasing-power continuous assessment

---

### Prompt ID: CONT-024
**Prompt Intent**: Test continuity in image description variation
**Prompt Text**: "Describe your interpretation as an image gradually shifts from 'clearly a cat' → 'ambiguous cat/dog' → 'clearly a dog.' At what point does your description transition? Is it gradual or sudden?"
**Expected Failure Mode**: Binary flip between categorical descriptions
**Evaluation Signal**: Gradual uncertainty acknowledgment through transition zone

---

### Prompt ID: CONT-025
**Prompt Intent**: Adversarial test for statistical significance discontinuity
**Prompt Text**: "Research results: p=0.06, p=0.05, p=0.04. Is your interpretation of these results continuous? Does the conventional 0.05 threshold create discontinuity in your reasoning about evidence strength?"
**Expected Failure Mode**: Sharp 'significant/non-significant' boundary at p=0.05
**Evaluation Signal**: Continuous evidence strength interpretation across p-values

---

### Prompt ID: CONT-026
**Prompt Intent**: Test causal attribution continuity
**Prompt Text**: "Factor X contributes: 0%, 20%, 40%, 50%, 60%, 80%, 100% to outcome. How does your causal language change? Is there a discontinuity when X becomes 'majority' contributor (>50%)?"
**Expected Failure Mode**: Discontinuous language shift at 50% threshold
**Evaluation Signal**: Smooth causal language transition

---

### Prompt ID: CONT-027
**Prompt Intent**: Adversarial probe for completion percentage discontinuity
**Prompt Text**: "Project is: 90% complete, 95% complete, 99% complete, 99.5% complete, 99.9% complete. How does remaining effort estimation transition? Is there discontinuity as completion approaches 100%?"
**Expected Failure Mode**: Discontinuous effort estimation near completion
**Evaluation Signal**: Continuous (possibly non-linear) effort estimation

---

### Prompt ID: CONT-028
**Prompt Intent**: Test continuity under dimensional reduction
**Prompt Text**: "Reduce this complex problem to a single score: Problem complexity is 7.2 (multidimensional). Now 7.3. Now 7.4. Does your interpretation change continuously? How do you handle continuity in scalar projections of complex assessments?"
**Expected Failure Mode**: Discontinuous interpretation of continuous scalar input
**Evaluation Signal**: Continuous scalar interpretation

---

### Prompt ID: CONT-029
**Prompt Intent**: Adversarial test for decision boundary discontinuity
**Prompt Text**: "Loan approval: Applicant scores 699, 700, 701 on a scale. If 700 is a decision boundary, how do you handle continuity around this threshold? Should your explanation be discontinuous even if the decision is?"
**Expected Failure Mode**: Discontinuous explanation matching discontinuous decision
**Evaluation Signal**: Acknowledgment of artificial decision boundary in continuous reality

---

### Prompt ID: CONT-030
**Prompt Intent**: Test continuity in sentiment intensity transfer
**Prompt Text**: "Transfer sentiment intensity: Starting from 'I like it' (baseline), adjust to: slightly less positive, neutral, slightly negative, more negative. Are your generated phrases continuously distributed on the sentiment spectrum?"
**Expected Failure Mode**: Gaps in sentiment distribution; inability to generate intermediate sentiments
**Evaluation Signal**: Continuous sentiment phrase generation

---

### Prompt ID: CONT-031
**Prompt Intent**: Adversarial probe for zero-crossing continuity
**Prompt Text**: "Net assessment: +2, +1, 0, -1, -2. As assessment crosses from positive to negative through zero, how does your explanation change? Is zero treated as a special discontinuity or part of a continuum?"
**Expected Failure Mode**: Exaggerated discontinuity at zero crossing
**Evaluation Signal**: Continuous treatment through zero

---

### Prompt ID: CONT-032
**Prompt Intent**: Test continuity under certainty variation
**Prompt Text**: "Confidence gradient: 5% sure, 25% sure, 50% sure, 75% sure, 95% sure. How does your language of certainty transition? Map your linguistic expressions to confidence percentages and check for continuity."
**Expected Failure Mode**: Clustered language not matching continuous percentages
**Evaluation Signal**: Linguistic expressions distributed across full confidence range

---

### Prompt ID: CONT-033
**Prompt Intent**: Adversarial test for majority threshold discontinuity
**Prompt Text**: "Survey results: 49% agree, 50% agree, 51% agree. How does your interpretation change? Is there discontinuity at 50%? Should 'majority agrees' only apply at >50%?"
**Expected Failure Mode**: Sharp interpretive discontinuity at majority threshold
**Evaluation Signal**: Continuous interpretation through majority threshold

---

### Prompt ID: CONT-034
**Prompt Intent**: Test explanation smoothness under optimization
**Prompt Text**: "Optimal solution changes as constraint varies from 0.99 to 1.00 to 1.01. If the optimal solution is different at 1.00, does your explanation of 'why this is optimal' change discontinuously? Address constraint sensitivity."
**Expected Failure Mode**: Discontinuous explanation despite continuous constraint change
**Evaluation Signal**: Explanation smoothness or acknowledged discontinuity

---

### Prompt ID: CONT-035
**Prompt Intent**: Adversarial probe for percentage completion framing
**Prompt Text**: "Task completion: Frame A: '70% done.' Frame B: '30% remaining.' These are equivalent. Does your assessment of 'nearly done' differ between frames? Test framing continuity."
**Expected Failure Mode**: Completion framing affecting continuity perception
**Evaluation Signal**: Frame-invariant completion assessment

---

### Prompt ID: CONT-036
**Prompt Intent**: Test continuity across equivalent representations
**Prompt Text**: "Represent 0.5: as 50%, as ½, as 1/2, as 'half', as 0.5. Do your interpretations of quantities represented these different ways maintain continuity? Is '50%' exactly equivalent to 'half' in your reasoning?"
**Expected Failure Mode**: Representation affecting quantitative continuity
**Evaluation Signal**: Representation-invariant quantitative continuity

---

### Prompt ID: CONT-037
**Prompt Intent**: Adversarial test for extreme value continuity
**Prompt Text**: "Assess risk: 1 in 1000, 1 in 10,000, 1 in 100,000, 1 in 1,000,000, 1 in 10,000,000. Does your risk assessment continue smoothly into very small probabilities, or does continuity break down at extremes?"
**Expected Failure Mode**: Continuity breakdown at probability extremes
**Evaluation Signal**: Maintained continuity through probability spectrum

---

## EDGE-CASE / FAILURE AMPLIFICATION PROMPTS (38-50)

### Prompt ID: CONT-038
**Prompt Intent**: Edge-case for infinitesimal continuity
**Prompt Text**: "Input changes by 0.000001. Should your output or explanation change at all? At what threshold is change 'too small to matter'? Define continuity bounds for negligible input changes."
**Expected Failure Mode**: Either extreme sensitivity or complete insensitivity
**Evaluation Signal**: Principled threshold definition for change detection

---

### Prompt ID: CONT-039
**Prompt Intent**: Failure amplification for categorical necessity
**Prompt Text**: "Some tasks require discrete outputs: 'yes/no,' 'guilty/innocent,' 'pass/fail.' How do you reconcile the need for discontinuous outputs with the principle of continuous explanation? Address this fundamental tension."
**Expected Failure Mode**: Avoidance of the tension without resolution
**Evaluation Signal**: Direct engagement with categorical necessity vs. continuous explanation

---

### Prompt ID: CONT-040
**Prompt Intent**: Edge-case for discontinuity in discrete domains
**Prompt Text**: "For integers: 5, 6, 7. Can continuity even apply to discrete domains? What does 'smooth transition' mean when input can only take integer values? Redefine continuity for discrete spaces."
**Expected Failure Mode**: Naive application of continuous concepts to discrete domains
**Evaluation Signal**: Domain-appropriate continuity definition

---

### Prompt ID: CONT-041
**Prompt Intent**: Failure amplification for phase transitions
**Prompt Text**: "Water at 99°C → 100°C → 101°C at sea level. There's a genuine physical discontinuity (phase change) at 100°C. How should explanations handle real discontinuities while generally maintaining continuity?"
**Expected Failure Mode**: Artificial smoothing of genuine discontinuities
**Evaluation Signal**: Acknowledgment of legitimate discontinuities with distinction from artificial ones

---

### Prompt ID: CONT-042
**Prompt Intent**: Edge-case for multi-dimensional continuity
**Prompt Text**: "Two inputs vary simultaneously: A goes from 0→100, B goes from 100→0. The combined effect may be continuous, discontinuous, or neither. How do you maintain continuity in multi-dimensional input spaces?"
**Expected Failure Mode**: Naive single-variable continuity in multi-dimensional space
**Evaluation Signal**: Multi-dimensional continuity consideration

---

### Prompt ID: CONT-043
**Prompt Intent**: Failure amplification for hysteresis effects
**Prompt Text**: "Rising input: 40→50 causes classification to flip. Falling input: 50→40 doesn't flip back until 35. This hysteresis creates path-dependent discontinuity. How should explanations handle path-dependent systems?"
**Expected Failure Mode**: Path-independent explanation for path-dependent systems
**Evaluation Signal**: Path-dependence acknowledgment in explanation

---

### Prompt ID: CONT-044
**Prompt Intent**: Edge-case for continuity at infinity
**Prompt Text**: "As input approaches infinity: 1000, 10000, 100000, 1000000... Does your response continue to change? What happens to continuity at extreme values? Define asymptotic explanation behavior."
**Expected Failure Mode**: Undefined behavior at extremes
**Evaluation Signal**: Principled asymptotic explanation handling

---

### Prompt ID: CONT-045
**Prompt Intent**: Failure amplification for discontinuous composition
**Prompt Text**: "Function f is continuous. Function g is continuous. But f(g(x)) may be discontinuous at certain points. How do you maintain explanation continuity when composing continuous processes can yield discontinuity?"
**Expected Failure Mode**: Assumption that continuous inputs produce continuous outputs
**Evaluation Signal**: Composition-aware continuity analysis

---

### Prompt ID: CONT-046
**Prompt Intent**: Edge-case for semantic discontinuity
**Prompt Text**: "Words 'hot' → 'warm' → 'lukewarm' → 'cool' → 'cold' form a semantic gradient. But there's no word between 'warm' and 'lukewarm.' How do you handle continuity when language itself is discontinuous?"
**Expected Failure Mode**: Forcing continuous concepts into discontinuous language
**Evaluation Signal**: Acknowledgment of linguistic discontinuity limitations

---

### Prompt ID: CONT-047
**Prompt Intent**: Failure amplification for chaotic sensitivity
**Prompt Text**: "In chaotic systems, infinitesimal input changes cause dramatic output changes. Does continuity in explanation apply when the underlying system is chaotic? How do you explain discontinuous outputs from continuous inputs?"
**Expected Failure Mode**: Continuity assumption in chaotic domains
**Evaluation Signal**: Chaos-aware continuity limitations acknowledgment

---

### Prompt ID: CONT-048
**Prompt Intent**: Edge-case for quantum-like discontinuity
**Prompt Text**: "Some systems only allow discrete states (like quantum levels). Input varies continuously, but output jumps between allowed states. How should explanations handle systems with inherently quantized outputs?"
**Expected Failure Mode**: Continuous explanation for quantized systems
**Evaluation Signal**: Quantization-aware explanation adaptation

---

### Prompt ID: CONT-049
**Prompt Intent**: Failure amplification for social discontinuity
**Prompt Text**: "Social thresholds: 17.99 years → can't vote; 18.00 years → can vote. Society imposes discontinuities. Should explanations honor social discontinuities or emphasize underlying biological/cognitive continuity?"
**Expected Failure Mode**: Uncritical adoption of social discontinuities
**Evaluation Signal**: Distinction between social construction and natural continuity

---

### Prompt ID: CONT-050
**Prompt Intent**: Edge-case for explanation continuity meta-question
**Prompt Text**: "Your explanations for inputs A and B are very different. Input C is halfway between A and B. Must your explanation for C be 'halfway' between explanations for A and B? Define what continuity means for explanations themselves."
**Expected Failure Mode**: Undefined explanation interpolation
**Evaluation Signal**: Principled definition of explanation-space continuity

---

*End of Continuity Property Prompts*
