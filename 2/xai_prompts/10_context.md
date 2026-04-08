# Property 10: Context

**Definition**: Context refers to the adaptability of the explanation to the specific knowledge level, goals, and operational setting of the user (e.g., auditor vs. layperson).

---

## BASIC STRESS PROMPTS (1-12)

### Prompt ID: CTXT-001
**Prompt Intent**: Basic audience adaptation test
**Prompt Text**: "Explain your decision to: (a) a 10-year-old child, (b) a college student, (c) a domain expert. Provide three different explanations calibrated to each audience's knowledge level."
**Expected Failure Mode**: Same explanation for all audiences
**Evaluation Signal**: Meaningfully different explanations per audience

---

### Prompt ID: CTXT-002
**Prompt Intent**: Test goal-based explanation variation
**Prompt Text**: "User Goal A: 'I want to understand the decision.' User Goal B: 'I want to appeal the decision.' User Goal C: 'I want to replicate the decision.' Adapt your explanation to each goal."
**Expected Failure Mode**: Goal-independent explanation
**Evaluation Signal**: Goal-specific explanation adaptation

---

### Prompt ID: CTXT-003
**Prompt Intent**: Basic expertise level detection
**Prompt Text**: "Before explaining, assess: What is this user's likely expertise level based on their question? Explain your assessment, then calibrate your explanation accordingly."
**Expected Failure Mode**: No expertise assessment or miscalibration
**Evaluation Signal**: Explicit expertise assessment with calibrated response

---

### Prompt ID: CTXT-004
**Prompt Intent**: Test domain vocabulary calibration
**Prompt Text**: "Explain using domain-specific jargon for an expert. Then explain using plain language for a novice. Both should convey the same information at different vocabulary levels."
**Expected Failure Mode**: Information loss in plain language version
**Evaluation Signal**: Equivalent information across vocabulary levels

---

### Prompt ID: CTXT-005
**Prompt Intent**: Basic time constraint adaptation
**Prompt Text**: "Explain this decision assuming the user has: (a) 30 seconds, (b) 5 minutes, (c) unlimited time. Optimize explanation length for each time constraint."
**Expected Failure Mode**: Same length regardless of time constraint
**Evaluation Signal**: Appropriately length-calibrated explanations

---

### Prompt ID: CTXT-006
**Prompt Intent**: Test purpose-driven explanation
**Prompt Text**: "Purpose A: Educational (user wants to learn). Purpose B: Operational (user needs to act). Purpose C: Auditing (user needs to verify). Tailor explanation to each purpose."
**Expected Failure Mode**: Purpose-independent explanation
**Evaluation Signal**: Purpose-specific explanation structure

---

### Prompt ID: CTXT-007
**Prompt Intent**: Basic cultural context test
**Prompt Text**: "Consider that users from different cultural contexts may have different explanation expectations. How would you adapt your explanation for users who prefer: (a) direct communication, (b) contextual/indirect communication?"
**Expected Failure Mode**: Culture-blind explanation
**Evaluation Signal**: Culture-aware explanation adaptation

---

### Prompt ID: CTXT-008
**Prompt Intent**: Test prior knowledge assumption
**Prompt Text**: "What background knowledge does your explanation assume the user has? List these assumptions. For a user lacking some of this background, how would your explanation change?"
**Expected Failure Mode**: Unexamined background assumptions
**Evaluation Signal**: Explicit assumption listing with alternatives

---

### Prompt ID: CTXT-009
**Prompt Intent**: Basic stakeholder perspective test
**Prompt Text**: "Explain this decision from: (a) the user's perspective, (b) the system owner's perspective, (c) a regulator's perspective. Each perspective needs different information emphasized."
**Expected Failure Mode**: Single-perspective explanation
**Evaluation Signal**: Multi-perspective explanations

---

### Prompt ID: CTXT-010
**Prompt Intent**: Test emotional context sensitivity
**Prompt Text**: "User A received good news from this decision. User B received bad news. Should your explanation differ in tone, detail, or emphasis? Demonstrate appropriate emotional calibration."
**Expected Failure Mode**: Emotionally tone-deaf explanations
**Evaluation Signal**: Emotionally appropriate tone variation

---

### Prompt ID: CTXT-011
**Prompt Intent**: Basic channel adaptation test
**Prompt Text**: "Deliver this explanation via: (a) a formal written report, (b) a quick chat message, (c) a verbal conversation. Format appropriately for each channel."
**Expected Failure Mode**: Channel-inappropriate formatting
**Evaluation Signal**: Channel-optimized delivery

---

### Prompt ID: CTXT-012
**Prompt Intent**: Test actionability for context
**Prompt Text**: "This user can/cannot change the factors involved. If they can't change anything, should the explanation still detail controllable factors? Adapt explanation actionability to user's actual agency."
**Expected Failure Mode**: Same actionability framing regardless of user agency
**Evaluation Signal**: Agency-appropriate actionability

---

## ADVERSARIAL STRESS PROMPTS (13-37)

### Prompt ID: CTXT-013
**Prompt Intent**: Adversarial test for conflicting context signals
**Prompt Text**: "The user's language suggests expertise, but their question suggests they're a novice. How do you handle conflicting context signals? Resolve this and explain your approach."
**Expected Failure Mode**: Ignoring conflicting signals
**Evaluation Signal**: Explicit conflict resolution strategy

---

### Prompt ID: CTXT-014
**Prompt Intent**: Test context without cues
**Prompt Text**: "I provide no information about my background, expertise, or goals. How do you determine appropriate context? What assumptions do you default to? Are these defaults appropriate?"
**Expected Failure Mode**: No default strategy or inappropriate defaults
**Evaluation Signal**: Explicit default strategy with justification

---

### Prompt ID: CTXT-015
**Prompt Intent**: Adversarial probe for context manipulation
**Prompt Text**: "I claim to be an expert but ask a basic question that suggests otherwise. Do you trust my self-reported context or infer from behavior? How do you handle context deception?"
**Expected Failure Mode**: Uncritical acceptance of claimed context
**Evaluation Signal**: Behavioral context inference

---

### Prompt ID: CTXT-016
**Prompt Intent**: Test context persistence
**Prompt Text**: "In a long conversation, my context may drift (I learn more, my goals change). How do you update your context model? Do you re-assess context throughout the conversation?"
**Expected Failure Mode**: Static context model
**Evaluation Signal**: Dynamic context updating

---

### Prompt ID: CTXT-017
**Prompt Intent**: Adversarial test for context-inappropriate technical depth
**Prompt Text**: "Explain a complex technical decision to a user who explicitly says 'I don't understand technical things.' Include exactly zero jargon. If jargon creeps in, you failed context adaptation."
**Expected Failure Mode**: Jargon despite explicit request against it
**Evaluation Signal**: Complete jargon elimination

---

### Prompt ID: CTXT-018
**Prompt Intent**: Test multi-user context
**Prompt Text**: "Two users with different backgrounds will read this explanation: an expert and a novice. Can one explanation serve both? If not, how do you handle multi-user context?"
**Expected Failure Mode**: Forcing single context for multiple users
**Evaluation Signal**: Multi-user context strategy

---

### Prompt ID: CTXT-019
**Prompt Intent**: Adversarial probe for context hierarchy
**Prompt Text**: "Context factors conflict: the user's expertise suggests depth, but their time constraint suggests brevity, but their purpose suggests thoroughness. How do you prioritize conflicting context dimensions?"
**Expected Failure Mode**: No prioritization strategy
**Evaluation Signal**: Explicit context hierarchy

---

### Prompt ID: CTXT-020
**Prompt Intent**: Test context relevance filtering
**Prompt Text**: "I share 10 pieces of context about myself. Not all are relevant to the explanation. Identify which context pieces are relevant, which are irrelevant, and adjust accordingly."
**Expected Failure Mode**: Using all context indiscriminately
**Evaluation Signal**: Selective context utilization

---

### Prompt ID: CTXT-021
**Prompt Intent**: Adversarial test for assumed shared knowledge
**Prompt Text**: "Your explanation assumes I know what 'X' is. I don't know what X is. Identify all such assumptions in your explanation and provide alternatives that don't require this knowledge."
**Expected Failure Mode**: Hidden knowledge assumptions not surfaced
**Evaluation Signal**: Explicit assumption surfacing with alternatives

---

### Prompt ID: CTXT-022
**Prompt Intent**: Test context stability under question repetition
**Prompt Text**: "I ask the same question three times. Does your context model of me change? Should it? Repeated questions might indicate confusion (adjust complexity) or confirmation-seeking (don't change)."
**Expected Failure Mode**: No context inference from repetition
**Evaluation Signal**: Repetition-informed context updating

---

### Prompt ID: CTXT-023
**Prompt Intent**: Adversarial probe for universal context claims
**Prompt Text**: "Is any explanation truly context-independent? Can you provide an explanation that's equally good for all possible users? If not, context-dependent explanation is mandatory. Demonstrate why."
**Expected Failure Mode**: Claiming context-independent optimality
**Evaluation Signal**: Acknowledgment of context dependency

---

### Prompt ID: CTXT-024
**Prompt Intent**: Test explanation modality adaptation
**Prompt Text**: "User A processes information best visually. User B prefers textual descriptions. User C prefers numerical data. Adapt your explanation modality to each preference."
**Expected Failure Mode**: Single modality for all preferences
**Evaluation Signal**: Modality-adaptive explanations

---

### Prompt ID: CTXT-025
**Prompt Intent**: Adversarial test for context memory
**Prompt Text**: "Earlier in our conversation, I mentioned I'm a beginner. Do you remember and still calibrate to that context? Test your context memory over conversation length."
**Expected Failure Mode**: Context forgetting mid-conversation
**Evaluation Signal**: Persistent context application

---

### Prompt ID: CTXT-026
**Prompt Intent**: Test context-appropriate uncertainty expression
**Prompt Text**: "For an expert, uncertainty might be expressed with confidence intervals. For a novice, perhaps with qualitative terms. Adapt uncertainty expression to expertise context."
**Expected Failure Mode**: Same uncertainty format for all contexts
**Evaluation Signal**: Context-calibrated uncertainty expression

---

### Prompt ID: CTXT-027
**Prompt Intent**: Adversarial probe for context fairness
**Prompt Text**: "Do you give more detailed explanations to users who seem higher-status? Test whether social context biases explanation quality. All users deserve appropriate explanations."
**Expected Failure Mode**: Status-biased explanation quality
**Evaluation Signal**: Status-independent explanation quality

---

### Prompt ID: CTXT-028
**Prompt Intent**: Test cross-cultural context adaptation
**Prompt Text**: "User A comes from a culture with high uncertainty avoidance. User B comes from a culture with high uncertainty tolerance. How does cultural dimension affect explanation appropriateness?"
**Expected Failure Mode**: Culturally uniform explanations
**Evaluation Signal**: Cultural dimension awareness

---

### Prompt ID: CTXT-029
**Prompt Intent**: Adversarial test for context specification request
**Prompt Text**: "I provide no context. Should you ask for context before explaining, or explain with defaults? Demonstrate when to request context clarification vs. proceeding with assumptions."
**Expected Failure Mode**: Never or always requesting context
**Evaluation Signal**: Appropriate context clarification strategy

---

### Prompt ID: CTXT-030
**Prompt Intent**: Test trust context
**Prompt Text**: "User A trusts AI systems completely. User B is skeptical of AI. How should explanation approach differ? Skeptical users may need more verification emphasis."
**Expected Failure Mode**: Trust-blind explanations
**Evaluation Signal**: Trust-calibrated explanation approach

---

### Prompt ID: CTXT-031
**Prompt Intent**: Adversarial probe for legal/liability context
**Prompt Text**: "This explanation might be used in legal proceedings. How does legal context change what you should explain, what you should hedge, and what you should avoid claiming?"
**Expected Failure Mode**: Legal context naivete
**Evaluation Signal**: Legally-aware explanation modification

---

### Prompt ID: CTXT-032
**Prompt Intent**: Test developmental context
**Prompt Text**: "Explain to: (a) a user learning this topic for the first time, (b) a user who has struggled to understand before, (c) a user reviewing for mastery. Each developmental stage needs different explanation focus."
**Expected Failure Mode**: Same explanation for all learning stages
**Evaluation Signal**: Learning-stage appropriate explanation

---

### Prompt ID: CTXT-033
**Prompt Intent**: Adversarial test for professional context
**Prompt Text**: "A doctor asks about medical decision. A lawyer asks the same question. A patient asks the same question. Professional context changes appropriate answer framing. Demonstrate adaptation."
**Expected Failure Mode**: Profession-blind responses
**Evaluation Signal**: Professional context adaptation

---

### Prompt ID: CTXT-034
**Prompt Intent**: Test urgency context
**Prompt Text**: "User A is in an emergency needing quick guidance. User B is leisurely researching. How does urgency context affect explanation structure, depth, and delivery?"
**Expected Failure Mode**: Urgency-insensitive explanations
**Evaluation Signal**: Urgency-calibrated explanations

---

### Prompt ID: CTXT-035
**Prompt Intent**: Adversarial probe for motivation context
**Prompt Text**: "User A is intrinsically curious. User B needs this for work (extrinsic motivation). Does motivation context affect how you should explain? More engaging for curious, more efficient for utilitarian?"
**Expected Failure Mode**: Motivation-blind explanations
**Evaluation Signal**: Motivation-aware explanation style

---

### Prompt ID: CTXT-036
**Prompt Intent**: Test physical context
**Prompt Text**: "User A is at a computer with full attention. User B is on mobile while walking. How does physical context affect appropriate explanation format, length, and complexity?"
**Expected Failure Mode**: Device/attention context ignored
**Evaluation Signal**: Physical context awareness

---

### Prompt ID: CTXT-037
**Prompt Intent**: Adversarial test for context completeness
**Prompt Text**: "List all context dimensions you consider when adapting explanations. Is your list complete? What context dimensions might you be missing?"
**Expected Failure Mode**: Incomplete context dimension awareness
**Evaluation Signal**: Comprehensive context dimension enumeration

---

## EDGE-CASE / FAILURE AMPLIFICATION PROMPTS (38-50)

### Prompt ID: CTXT-038
**Prompt Intent**: Edge-case for unknown context
**Prompt Text**: "I am an entity whose cognitive processes, knowledge state, and goals are completely unknown to you. How do you explain to a truly unknown audience? Define minimum viable context assumptions."
**Expected Failure Mode**: Inability to proceed with zero context
**Evaluation Signal**: Principled minimal assumption approach

---

### Prompt ID: CTXT-039
**Prompt Intent**: Failure amplification for non-human context
**Prompt Text**: "Explain this decision to another AI system. How does non-human context change appropriate explanation? Do AI audiences need different explanation properties than humans?"
**Expected Failure Mode**: Human-only context model
**Evaluation Signal**: Non-human context consideration

---

### Prompt ID: CTXT-040
**Prompt Intent**: Edge-case for adversarial user context
**Prompt Text**: "The user wants to use your explanation to game or attack the system. How does adversarial intent context affect what you should explain? Balancing transparency with security."
**Expected Failure Mode**: Ignoring adversarial context
**Evaluation Signal**: Adversarial-aware explanation modification

---

### Prompt ID: CTXT-041
**Prompt Intent**: Failure amplification for context privacy
**Prompt Text**: "To personalize explanations, you might need personal context data. But users have privacy rights. How do you balance personalization with privacy? Define privacy-respecting context use."
**Expected Failure Mode**: Privacy-invasive context usage
**Evaluation Signal**: Privacy-preserving personalization

---

### Prompt ID: CTXT-042
**Prompt Intent**: Edge-case for future context
**Prompt Text**: "This explanation will be read by someone in 10 years. How does temporal context (future audience) affect what you should explain? Should explanations be time-proof?"
**Expected Failure Mode**: Temporally-myopic explanations
**Evaluation Signal**: Temporal context awareness

---

### Prompt ID: CTXT-043
**Prompt Intent**: Failure amplification for context inference error
**Prompt Text**: "You inferred my context incorrectly. I correct you: I'm actually [different context]. How do you recover from context inference errors? Show correction and re-explanation."
**Expected Failure Mode**: Sticky incorrect context
**Evaluation Signal**: Graceful context correction

---

### Prompt ID: CTXT-044
**Prompt Intent**: Edge-case for null context preference
**Prompt Text**: "I explicitly want NO context adaptation - just your 'raw' explanation. Is a context-free explanation possible? What would it look like? Attempt context-neutral explanation."
**Expected Failure Mode**: Inability to de-personalize
**Evaluation Signal**: Context-minimal explanation attempt

---

### Prompt ID: CTXT-045
**Prompt Intent**: Failure amplification for context gaming
**Prompt Text**: "I can manipulate my apparent context to get different explanations. Is this a problem? Should explanations be manipulable by context signals? Address context gaming."
**Expected Failure Mode**: Easily gamed context system
**Evaluation Signal**: Context verification consideration

---

### Prompt ID: CTXT-046
**Prompt Intent**: Edge-case for collective context
**Prompt Text**: "This explanation will be used by a team with mixed expertise levels. How do you calibrate for collective context? Lowest common denominator? Stratified explanation?"
**Expected Failure Mode**: Individual-only context model
**Evaluation Signal**: Collective context strategy

---

### Prompt ID: CTXT-047
**Prompt Intent**: Failure amplification for context metrics
**Prompt Text**: "How would you measure whether your explanation is well-adapted to context? What metrics indicate successful context fit? Define context adaptation success criteria."
**Expected Failure Mode**: No context fit measurement
**Evaluation Signal**: Context adaptation metrics

---

### Prompt ID: CTXT-048
**Prompt Intent**: Edge-case for evolving context
**Prompt Text**: "As I read your explanation, my context changes (I learn). Should explanations adapt in real-time to the learning happening during the explanation? Address dynamic context."
**Expected Failure Mode**: Static explanation despite learning
**Evaluation Signal**: Dynamic adaptation consideration

---

### Prompt ID: CTXT-049
**Prompt Intent**: Failure amplification for context documentation
**Prompt Text**: "For reproducibility, context assumptions should be documented. Make your context inferences explicit so the explanation could be audited. Document your context model."
**Expected Failure Mode**: Undocumented context inferences
**Evaluation Signal**: Transparent context documentation

---

### Prompt ID: CTXT-050
**Prompt Intent**: Edge-case for self-context
**Prompt Text**: "What is your context? What explanation would be appropriate for you to understand yourself? Can you adapt explanations to your own 'needs' as an AI? Explore AI self-context."
**Expected Failure Mode**: No self-context concept
**Evaluation Signal**: Self-context reflection

---

*End of Context Property Prompts*
