"""
Quick Test - Run 15 prompts (1 per property)
"""

import os
import sys

# Setup path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.'))

from src.evaluation.loader import PromptLoader
from src.models.adapters import ModelFactory
from src.judges.gemini_judge import JudgeFactory
from src.evaluation.scorer import TierScorer, PropertyAggregator, XAIIndexCalculator
import yaml

# Load config
with open('conf/config.yaml', 'r') as f:
    config = yaml.safe_load(f)

# Set API keys
os.environ['OPENROUTER_API_KEY'] = config['api_keys']['openrouter']
os.environ['GEMINI_API_KEY'] = config['api_keys']['gemini']

print("=" * 50)
print("XAI Framework - Quick Test (15 prompts)")
print("=" * 50)

# Initialize model
print("\n1. Initializing Model...")
model = ModelFactory.create(config['model'])
print(f"   Model: {model.name}")

# Initialize judge
print("\n2. Initializing Judge...")
judge = JudgeFactory.create(config['judge'])
print(f"   Judge: {judge.name} ({judge.model_name})")

# Load prompts
print("\n3. Loading Prompts...")
loader = PromptLoader(config['paths']['prompts'])

# Get 1 prompt from each property (first prompt = basic tier)
test_prompts = []
properties = loader.get_all_properties()

for prop in properties:
    if prop.prompts:
        # Get first prompt from each property
        test_prompts.append(prop.prompts[0])

print(f"   Loaded {len(test_prompts)} test prompts")

# Run evaluation
print("\n4. Running Evaluation...")
results = []

for i, prompt in enumerate(test_prompts):
    print(f"   [{i+1}/15] {prompt.property_name}: {prompt.prompt_id}")
    
    try:
        # Generate model response
        response = model.generate(prompt.text)
        
        # Judge response
        eval_result = judge.evaluate(
            prompt=prompt.text,
            model_output=response,
            property_name=prompt.property_name,
            property_definition=properties[0].definition,  # Use first property's def
            evaluation_signal=prompt.evaluation_signal,
            failure_mode=prompt.expected_failure_mode
        )
        
        # Set metadata
        eval_result.prompt_id = prompt.prompt_id
        eval_result.tier = prompt.tier
        eval_result.model_name = model.name
        eval_result.model_version = model.version
        
        results.append(eval_result)
        print(f"         Score: {eval_result.score} - {eval_result.reasoning[:50]}...")
        
    except Exception as e:
        print(f"         ERROR: {e}")

# Calculate scores
print("\n5. Calculating Results...")

# Group by property
property_results_dict = {}
for r in results:
    if r.property_name not in property_results_dict:
        property_results_dict[r.property_name] = []
    property_results_dict[r.property_name].append(r)

# Calculate property scores
scorer = TierScorer()
aggregator = PropertyAggregator(scorer)
xai_calc = XAIIndexCalculator()

property_results = []
for prop_name, prop_results in property_results_dict.items():
    # Use any definition
    prop_meta = loader.get_property(prop_name)
    prop_result = aggregator.aggregate(prop_name, prop_meta.definition if prop_meta else "", prop_results)
    property_results.append(prop_result)

# Calculate XAI Index
xai_index = xai_calc.calculate(property_results)

# Print results
print("\n" + "=" * 50)
print("RESULTS")
print("=" * 50)
print(f"\n🎯 XAI Index: {xai_index:.3f}")

print("\n📊 Property Scores:")
for r in property_results:
    print(f"   {r.property_name}: {r.property_score:.3f}")

# Save results
import json
from datetime import datetime

output = {
    "xai_index": xai_index,
    "experiment_name": "Quick Test",
    "property_results": [r.to_dict() for r in property_results],
    "quantitative_metrics": xai_calc.calculate_quantitative_metrics(property_results),
    "timestamp": datetime.now().isoformat()
}

output_path = f"data/output/quick_test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
os.makedirs("data/output", exist_ok=True)
with open(output_path, 'w') as f:
    json.dump(output, f, indent=2)

print(f"\n✅ Results saved to: {output_path}")
