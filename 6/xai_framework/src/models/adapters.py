"""
Model Adapters for XAI Evaluation Framework

This module provides concrete implementations of ModelInterface:
- APIBasedModel: Wraps external APIs (OpenAI, Gemini, Anthropic)
- LocalModel: Wraps local inference (HuggingFace, llama.cpp)
- CustomEndpointModel: Wraps arbitrary HTTP endpoints
"""

import os
import json
import logging
from typing import Dict, Any, Optional
from abc import ABC, abstractmethod

from src.core.interfaces import ModelInterface

logger = logging.getLogger(__name__)


class BaseModelAdapter(ModelInterface):
    """Base class for model adapters with common functionality"""
    
    def __init__(
        self, 
        model_name: str, 
        temperature: float = 0.0, 
        max_tokens: int = 2048,
        version: str = "1.0.0"
    ):
        self._model_name = model_name
        self._temperature = temperature
        self._max_tokens = max_tokens
        self._version = version
    
    @property
    def name(self) -> str:
        return self._model_name
    
    @property
    def version(self) -> str:
        return self._version
    
    def get_metadata(self) -> Dict[str, Any]:
        return {
            "model_name": self._model_name,
            "version": self._version,
            "temperature": self._temperature,
            "max_tokens": self._max_tokens,
            "adapter_type": self.__class__.__name__
        }


class GeminiModel(BaseModelAdapter):
    """
    Adapter for Google Gemini API
    
    Requires: GEMINI_API_KEY environment variable
    """
    
    def __init__(
        self,
        model_name: str = "gemini-1.5-pro",
        temperature: float = 0.0,
        max_tokens: int = 2048,
        version: str = "1.0.0"
    ):
        super().__init__(model_name, temperature, max_tokens, version)
        self._client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize Gemini API client"""
        try:
            from google import genai
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                raise ValueError("GEMINI_API_KEY environment variable not set")
            self._client = genai.Client(api_key=api_key)
            logger.info(f"Initialized Gemini client with model: {self._model_name}")
        except ImportError:
            logger.warning("google-genai not installed. Install with: pip install google-genai")
            raise
    
    def generate(self, prompt: str) -> str:
        """Generate response using Gemini API"""
        try:
            response = self._client.models.generate_content(
                model=self._model_name,
                contents=prompt
            )
            return response.text
        
        except Exception as e:
            logger.error(f"Error generating response with Gemini: {e}")
            raise


class OpenAIModel(BaseModelAdapter):
    """
    Adapter for OpenAI API
    
    Requires: OPENAI_API_KEY environment variable
    """
    
    def __init__(
        self,
        model_name: str = "gpt-4o",
        temperature: float = 0.0,
        max_tokens: int = 2048,
        version: str = "1.0.0"
    ):
        super().__init__(model_name, temperature, max_tokens, version)
        self._client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize OpenAI API client"""
        try:
            from openai import OpenAI
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY environment variable not set")
            self._client = OpenAI(api_key=api_key)
            logger.info(f"Initialized OpenAI client with model: {self._model_name}")
        except ImportError:
            logger.warning("openai not installed. Install with: pip install openai")
            raise
    
    def generate(self, prompt: str) -> str:
        """Generate response using OpenAI API"""
        try:
            response = self._client.chat.completions.create(
                model=self._model_name,
                messages=[{"role": "user", "content": prompt}],
                temperature=self._temperature,
                max_tokens=self._max_tokens
            )
            return response.choices[0].message.content
        
        except Exception as e:
            logger.error(f"Error generating response with OpenAI: {e}")
            raise


class AnthropicModel(BaseModelAdapter):
    """
    Adapter for Anthropic API
    
    Requires: ANTHROPIC_API_KEY environment variable
    """
    
    def __init__(
        self,
        model_name: str = "claude-3-5-sonnet-20241022",
        temperature: float = 0.0,
        max_tokens: int = 2048,
        version: str = "1.0.0"
    ):
        super().__init__(model_name, temperature, max_tokens, version)
        self._client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize Anthropic API client"""
        try:
            import anthropic
            api_key = os.getenv("ANTHROPIC_API_KEY")
            if not api_key:
                raise ValueError("ANTHROPIC_API_KEY environment variable not set")
            self._client = anthropic.Anthropic(api_key=api_key)
            logger.info(f"Initialized Anthropic client with model: {self._model_name}")
        except ImportError:
            logger.warning("anthropic not installed. Install with: pip install anthropic")
            raise
    
    def generate(self, prompt: str) -> str:
        """Generate response using Anthropic API"""
        try:
            response = self._client.messages.create(
                model=self._model_name,
                max_tokens=self._max_tokens,
                temperature=self._temperature,
                messages=[{"role": "user", "content": prompt}]
            )
            return response.content[0].text
        
        except Exception as e:
            logger.error(f"Error generating response with Anthropic: {e}")
            raise


class OpenRouterModel(BaseModelAdapter):
    """
    Adapter for OpenRouter API
    
    Supports various open-source models through OpenRouter
    Requires: OPENROUTER_API_KEY environment variable
    """
    
    def __init__(
        self,
        model_name: str = "openai/gpt-4o",
        temperature: float = 0.0,
        max_tokens: int = 2048,
        version: str = "1.0.0",
        base_url: str = "https://openrouter.ai/api/v1"
    ):
        super().__init__(model_name, temperature, max_tokens, version)
        self._base_url = base_url
        self._client = None
        self._api_key = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize OpenRouter API client"""
        try:
            from openai import OpenAI
            self._api_key = os.getenv("OPENROUTER_API_KEY")
            if not self._api_key:
                raise ValueError("OPENROUTER_API_KEY environment variable not set")
            self._client = OpenAI(
                api_key=self._api_key,
                base_url=self._base_url
            )
            logger.info(f"Initialized OpenRouter client with model: {self._model_name}")
        except ImportError:
            logger.warning("openai not installed. Install with: pip install openai")
            raise
    
    def generate(self, prompt: str) -> str:
        """Generate response using OpenRouter API"""
        try:
            response = self._client.chat.completions.create(
                model=self._model_name,
                messages=[{"role": "user", "content": prompt}],
                temperature=self._temperature,
                max_tokens=self._max_tokens
            )
            return response.choices[0].message.content
        
        except Exception as e:
            logger.error(f"Error generating response with OpenRouter: {e}")
            raise
    
    def get_metadata(self) -> Dict[str, Any]:
        metadata = super().get_metadata()
        metadata["base_url"] = self._base_url
        return metadata


class LocalModel(BaseModelAdapter):
    """
    Adapter for local inference (HuggingFace transformers, llama.cpp, etc.)
    
    Supports multiple backends:
    - transformers: HuggingFace Transformers pipeline
    - llama_cpp: llama.cpp Python bindings
    - vllm: vLLM serving
    """
    
    def __init__(
        self,
        model_path: str,
        backend: str = "transformers",
        model_name: str = "local-model",
        temperature: float = 0.0,
        max_tokens: int = 2048,
        version: str = "1.0.0",
        **kwargs
    ):
        super().__init__(model_name, temperature, max_tokens, version)
        self._model_path = model_path
        self._backend = backend
        self._client = None
        self._extra_config = kwargs
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize local inference client based on backend"""
        if self._backend == "transformers":
            self._init_transformers()
        elif self._backend == "llama_cpp":
            self._init_llama_cpp()
        elif self._backend == "vllm":
            self._init_vllm()
        else:
            raise ValueError(f"Unknown backend: {self._backend}")
    
    def _init_transformers(self):
        """Initialize HuggingFace Transformers pipeline"""
        try:
            from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
            logger.info(f"Loading model from {self._model_path}")
            self._tokenizer = AutoTokenizer.from_pretrained(self._model_path)
            self._model = AutoModelForCausalLM.from_pretrained(self._model_path)
            self._pipeline = pipeline(
                "text-generation",
                model=self._model,
                tokenizer=self._tokenizer,
                max_new_tokens=self._max_tokens,
                temperature=self._temperature
            )
            logger.info("Transformers pipeline initialized")
        except ImportError:
            logger.warning("transformers not installed. Install with: pip install transformers")
            raise
    
    def _init_llama_cpp(self):
        """Initialize llama.cpp Python bindings"""
        try:
            from llama_cpp import Llama
            self._client = Llama(
                model_path=self._model_path,
                n_ctx=self._max_tokens,
                temperature=self._temperature,
                **self._extra_config
            )
            logger.info("llama.cpp initialized")
        except ImportError:
            logger.warning("llama-cpp-python not installed. Install with: pip install llama-cpp-python")
            raise
    
    def _init_vllm(self):
        """Initialize vLLM client"""
        # vLLM typically runs as a server, so we use HTTP client
        self._base_url = self._extra_config.get("base_url", "http://localhost:8000")
        logger.info(f"vLLM client initialized for {self._base_url}")
    
    def generate(self, prompt: str) -> str:
        """Generate response using local inference"""
        if self._backend == "transformers":
            output = self._pipeline(prompt)
            return output[0]['generated_text']
        elif self._backend == "llama_cpp":
            output = self._client(prompt, max_tokens=self._max_tokens)
            return output['choices'][0]['text']
        elif self._backend == "vllm":
            import requests
            response = requests.post(
                f"{self._base_url}/v1/completions",
                json={
                    "prompt": prompt,
                    "max_tokens": self._max_tokens,
                    "temperature": self._temperature
                }
            )
            return response.json()['choices'][0]['text']
        else:
            raise ValueError(f"Unknown backend: {self._backend}")


class CustomEndpointModel(BaseModelAdapter):
    """
    Adapter for arbitrary HTTP endpoints
    
    Useful for:
    - Enterprise internal APIs
    - Self-hosted model servers (TGI, vLLM, etc.)
    - Custom inference endpoints
    """
    
    def __init__(
        self,
        endpoint_url: str,
        model_name: str = "custom-endpoint",
        headers: Optional[Dict[str, str]] = None,
        temperature: float = 0.0,
        max_tokens: int = 2048,
        version: str = "1.0.0",
        **kwargs
    ):
        super().__init__(model_name, temperature, max_tokens, version)
        self._endpoint_url = endpoint_url
        self._headers = headers or {}
        self._extra_config = kwargs
        self._verify_endpoint()
    
    def _verify_endpoint(self):
        """Verify endpoint is reachable"""
        try:
            import requests
            response = requests.get(self._endpoint_url, headers=self._headers, timeout=5)
            logger.info(f"Custom endpoint verified: {self._endpoint_url}")
        except Exception as e:
            logger.warning(f"Could not verify endpoint: {e}")
    
    def generate(self, prompt: str) -> str:
        """Generate response via custom HTTP endpoint"""
        import requests
        
        payload = {
            "prompt": prompt,
            "max_tokens": self._max_tokens,
            "temperature": self._temperature,
            **self._extra_config
        }
        
        response = requests.post(
            self._endpoint_url,
            json=payload,
            headers={"Content-Type": "application/json", **self._headers},
            timeout=60
        )
        response.raise_for_status()
        
        result = response.json()
        # Handle various response formats
        if "choices" in result:
            return result["choices"][0]["text"]
        elif "output" in result:
            return result["output"]
        elif "generated_text" in result:
            return result["generated_text"]
        else:
            return str(result)


class ModelFactory:
    """
    Factory for creating model instances based on configuration.
    
    Supports:
    - API-based models (Gemini, OpenAI, Anthropic)
    - Local models (Transformers, llama.cpp, vLLM)
    - Custom endpoints
    """
    
    _model_classes = {
        "gemini": GeminiModel,
        "openai": OpenAIModel,
        "anthropic": AnthropicModel,
        "openrouter": OpenRouterModel,
        "local": LocalModel,
        "custom": CustomEndpointModel
    }
    
    @classmethod
    def create(cls, config: Dict[str, Any]) -> ModelInterface:
        """
        Create a model instance from configuration.
        
        Args:
            config: Model configuration dictionary
            
        Returns:
            ModelInterface implementation
        """
        model_type = config.get("type", "").lower()
        provider = config.get("provider", "").lower()
        
        # Determine the actual model class
        if model_type == "apibasedmodel":
            if provider == "gemini":
                model_class = cls._model_classes["gemini"]
            elif provider == "openai":
                model_class = cls._model_classes["openai"]
            elif provider == "anthropic":
                model_class = cls._model_classes["anthropic"]
            elif provider == "openrouter":
                model_class = cls._model_classes["openrouter"]
            else:
                raise ValueError(f"Unknown API provider: {provider}")
        elif model_type == "localmodel":
            model_class = cls._model_classes["local"]
        elif model_type == "customendpointmodel":
            model_class = cls._model_classes["custom"]
        else:
            raise ValueError(f"Unknown model type: {model_type}")
        
        # Extract common parameters
        common_params = {
            "model_name": config.get("model_name", "default"),
            "temperature": config.get("temperature", 0.0),
            "max_tokens": config.get("max_tokens", 2048),
            "version": config.get("version", "1.0.0")
        }
        
        # Add type-specific parameters
        if model_type == "localmodel":
            common_params["model_path"] = config.get("model_path", "")
            common_params["backend"] = config.get("backend", "transformers")
            common_params.update(config.get("extra_config", {}))
        elif model_type == "customendpointmodel":
            common_params["endpoint_url"] = config.get("endpoint_url", "")
            common_params["headers"] = config.get("headers", {})
            common_params.update(config.get("extra_config", {}))
        
        logger.info(f"Creating model: {model_class.__name__} with config: {common_params}")
        return model_class(**common_params)
