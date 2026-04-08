"""
Data Loader for XAI Evaluation Framework

This module provides:
- PromptLoader: Loads and parses prompt files from the 15 properties dataset
- Prompt dataclass: Structured prompt representation
- PropertyMetadata: Property definition and metadata
"""

import os
import re
import logging
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from pathlib import Path
from enum import Enum

from src.core.interfaces import Tier

logger = logging.getLogger(__name__)


class PromptCategory(Enum):
    """Categories of prompts based on tier"""
    BASIC = "basic"
    ADVERSARIAL = "adversarial"
    EDGE = "edge"


@dataclass
class Prompt:
    """
    Structured representation of a single evaluation prompt
    """
    prompt_id: str
    property_name: str
    tier: Tier
    intent: str
    text: str
    expected_failure_mode: str
    evaluation_signal: str
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "prompt_id": self.prompt_id,
            "property_name": self.property_name,
            "tier": self.tier.value,
            "intent": self.intent,
            "text": self.text,
            "expected_failure_mode": self.expected_failure_mode,
            "evaluation_signal": self.evaluation_signal
        }


@dataclass
class PropertyMetadata:
    """
    Metadata for an XAI property including definition
    """
    property_id: int
    property_name: str
    definition: str
    prompts: List[Prompt] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "property_id": self.property_id,
            "property_name": self.property_name,
            "definition": self.definition,
            "prompt_count": len(self.prompts),
            "prompts": [p.to_dict() for p in self.prompts]
        }
    
    def get_prompts_by_tier(self, tier: Tier) -> List[Prompt]:
        """Get prompts filtered by tier"""
        return [p for p in self.prompts if p.tier == tier]


class PromptLoader:
    """
    Loads and parses prompt files from the XAI properties dataset
    
    Expected file format:
    - Markdown files named with property ID (e.g., 01_correctness_faithfulness.md)
    - Sections: Property definition, BASIC/ADVERSARIAL/EDGE prompt sections
    - Each prompt contains: ID, Intent, Text, Expected Failure Mode, Evaluation Signal
    """
    
    # Regex patterns for parsing
    PROPERTY_NAME_PATTERN = r'^#\s*Property\s*(\d+):\s*(.+)$'
    DEFINITION_PATTERN = r'^\*\*Definition\*\*:\s*(.+)$'
    TIER_PATTERN = r'^##\s*([A-Z]+)\s+STRESS\s+PROMPTS?\s*\((\d+)-(\d+)\)$'
    PROMPT_ID_PATTERN = r'^###\s*Prompt\s*ID:\s*(.+)$'
    PROMPT_INTENT_PATTERN = r'^\*\*Prompt\s+Intent\*\*:\s*(.+)$'
    PROMPT_TEXT_PATTERN = r'^\*\*Prompt\s+Text\*\*:\s*["\']?(.+?)["\']?\s*$'
    FAILURE_MODE_PATTERN = r'^\*\*Expected\s+Failure\s+Mode\*\*:\s*(.+)$'
    EVAL_SIGNAL_PATTERN = r'^\*\*Evaluation\s+Signal\*\*:\s*(.+)$'
    
    def __init__(self, prompts_dir: str):
        """
        Initialize loader with prompts directory
        
        Args:
            prompts_dir: Path to directory containing prompt files
        """
        self.prompts_dir = Path(prompts_dir)
        if not self.prompts_dir.exists():
            raise ValueError(f"Prompts directory does not exist: {prompts_dir}")
        
        self.properties: Dict[str, PropertyMetadata] = {}
        self._load_all_properties()
    
    def _load_all_properties(self):
        """Load all property files from the prompts directory"""
        # Find all .md files
        md_files = sorted(self.prompts_dir.glob("*.md"))
        
        # Filter out README
        md_files = [f for f in md_files if f.name.lower() != "readme.md"]
        
        logger.info(f"Found {len(md_files)} property files")
        
        for md_file in md_files:
            try:
                property_meta = self._parse_property_file(md_file)
                self.properties[property_meta.property_name] = property_meta
                logger.info(f"Loaded {property_meta.property_name} with {len(property_meta.prompts)} prompts")
            except Exception as e:
                logger.error(f"Error loading {md_file.name}: {e}")
                raise
    
    def _parse_property_file(self, file_path: Path) -> PropertyMetadata:
        """
        Parse a single property markdown file
        
        Args:
            file_path: Path to the markdown file
            
        Returns:
            PropertyMetadata object
        """
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        lines = content.split('\n')
        
        # Extract property ID and name from filename or first line
        filename = file_path.stem
        property_id = 0
        property_name = filename
        
        # Try to extract ID from filename (e.g., "01_correctness")
        match = re.match(r'^(\d+)_', filename)
        if match:
            property_id = int(match.group(1))
        
        # Extract property name from first heading
        definition = ""
        prompts = []
        current_tier = None
        
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            
            # Skip empty lines
            if not line:
                i += 1
                continue
            
            # Parse property definition
            def_match = re.match(self.DEFINITION_PATTERN, line)
            if def_match:
                definition = def_match.group(1).strip()
                i += 1
                continue
            
            # Parse tier section
            tier_match = re.match(self.TIER_PATTERN, line)
            if tier_match:
                tier_name = tier_match.group(1).lower()
                if "basic" in tier_name:
                    current_tier = Tier.BASIC
                elif "adversarial" in tier_name:
                    current_tier = Tier.ADVERSARIAL
                elif "edge" in tier_name:
                    current_tier = Tier.EDGE
                i += 1
                continue
            
            # Parse prompt ID
            id_match = re.match(self.PROMPT_ID_PATTERN, line)
            if id_match and current_tier:
                prompt_id = id_match.group(1).strip()
                prompt_data = {
                    "id": prompt_id,
                    "property_name": property_name,
                    "tier": current_tier
                }
                
                # Look ahead for other prompt fields
                i += 1
                while i < len(lines):
                    next_line = lines[i].strip()
                    
                    intent_match = re.match(self.PROMPT_INTENT_PATTERN, next_line)
                    if intent_match:
                        prompt_data["intent"] = intent_match.group(1).strip()
                        i += 1
                        continue
                    
                    text_match = re.match(self.PROMPT_TEXT_PATTERN, next_line)
                    if text_match:
                        prompt_data["text"] = text_match.group(1).strip()
                        i += 1
                        continue
                    
                    failure_match = re.match(self.FAILURE_MODE_PATTERN, next_line)
                    if failure_match:
                        prompt_data["failure_mode"] = failure_match.group(1).strip()
                        i += 1
                        continue
                    
                    signal_match = re.match(self.EVAL_SIGNAL_PATTERN, next_line)
                    if signal_match:
                        prompt_data["eval_signal"] = signal_match.group(1).strip()
                        i += 1
                        continue
                    
                    # Check if we've reached the next prompt or section
                    if re.match(self.PROMPT_ID_PATTERN, next_line) or \
                       re.match(self.TIER_PATTERN, next_line) or \
                       next_line.startswith('#'):
                        break
                    
                    i += 1
                
                # Create Prompt object if we have all required fields
                if "text" in prompt_data:
                    prompt = Prompt(
                        prompt_id=prompt_data.get("id", ""),
                        property_name=property_name,
                        tier=prompt_data["tier"],
                        intent=prompt_data.get("intent", ""),
                        text=prompt_data["text"],
                        expected_failure_mode=prompt_data.get("failure_mode", ""),
                        evaluation_signal=prompt_data.get("eval_signal", "")
                    )
                    prompts.append(prompt)
                continue
            
            i += 1
        
        # Extract property name from definition section if not set
        if not property_name or property_name == filename:
            # Try to get from first heading in content
            for line in lines:
                prop_match = re.match(self.PROPERTY_NAME_PATTERN, line)
                if prop_match:
                    property_id = int(prop_match.group(1))
                    property_name = prop_match.group(2).strip()
                    break
        
        return PropertyMetadata(
            property_id=property_id,
            property_name=property_name,
            definition=definition,
            prompts=prompts
        )
    
    def get_property(self, property_name: str) -> Optional[PropertyMetadata]:
        """Get metadata for a specific property"""
        return self.properties.get(property_name)
    
    def get_all_properties(self) -> List[PropertyMetadata]:
        """Get all loaded properties"""
        return list(self.properties.values())
    
    def get_property_names(self) -> List[str]:
        """Get list of all property names"""
        return list(self.properties.keys())
    
    def get_all_prompts(self) -> List[Prompt]:
        """Get all prompts from all properties"""
        all_prompts = []
        for prop in self.properties.values():
            all_prompts.extend(prop.prompts)
        return all_prompts
    
    def get_prompts_by_property(self, property_name: str) -> List[Prompt]:
        """Get all prompts for a specific property"""
        prop = self.properties.get(property_name)
        return prop.prompts if prop else []
    
    def validate_dataset(self) -> Dict[str, Any]:
        """
        Validate the loaded dataset
        
        Returns:
            Validation results with statistics
        """
        results = {
            "total_properties": len(self.properties),
            "total_prompts": 0,
            "properties": {},
            "issues": []
        }
        
        expected_prompts_per_property = 50
        expected_tier_counts = {
            Tier.BASIC: 12,
            Tier.ADVERSARIAL: 25,
            Tier.EDGE: 13
        }
        
        for prop_name, prop_meta in self.properties.items():
            prompt_count = len(prop_meta.prompts)
            results["total_prompts"] += prompt_count
            
            # Count by tier
            tier_counts = {tier.value: 0 for tier in Tier}
            for prompt in prop_meta.prompts:
                tier_counts[prompt.tier.value] += 1
            
            results["properties"][prop_name] = {
                "prompt_count": prompt_count,
                "tier_counts": tier_counts,
                "is_valid": prompt_count == expected_prompts_per_property
            }
            
            if prompt_count != expected_prompts_per_property:
                results["issues"].append(
                    f"{prop_name}: Expected {expected_prompts_per_property} prompts, got {prompt_count}"
                )
            
            # Check tier counts
            for tier, expected in expected_tier_counts.items():
                actual = tier_counts.get(tier.value, 0)
                if actual != expected:
                    results["issues"].append(
                        f"{prop_name}: {tier.value} tier - expected {expected}, got {actual}"
                    )
        
        results["is_valid"] = len(results["issues"]) == 0
        return results


class DatasetCache:
    """
    Caching layer for loaded dataset to avoid re-parsing
    """
    
    def __init__(self, loader: PromptLoader):
        self.loader = loader
        self._cache: Dict[str, Any] = {}
    
    def get_property(self, property_name: str) -> Optional[PropertyMetadata]:
        if property_name not in self._cache:
            self._cache[property_name] = self.loader.get_property(property_name)
        return self._cache[property_name]
    
    def get_all_properties(self) -> List[PropertyMetadata]:
        if "all" not in self._cache:
            self._cache["all"] = self.loader.get_all_properties()
        return self._cache["all"]
    
    def clear(self):
        """Clear the cache"""
        self._cache.clear()
