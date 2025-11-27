"""LLM client for content generation"""

import os
from typing import Dict, List, Optional
from openai import OpenAI
from tenacity import retry, stop_after_attempt, wait_exponential

from pydantic_settings import BaseSettings


class LLMSettings(BaseSettings):
    """LLM configuration settings"""

    openai_api_key: Optional[str] = None
    model: str = "gpt-4-turbo-preview"
    temperature: float = 0.7
    max_tokens: int = 4000

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


class LLMClient:
    """Client for interacting with LLM APIs"""

    def __init__(self, settings: Optional[LLMSettings] = None):
        """
        Initialize LLM client.

        Args:
            settings: Optional LLM settings. If None, loads from environment.
        """
        self.settings = settings or LLMSettings()
        self.api_key = (
            self.settings.openai_api_key or os.getenv("OPENAI_API_KEY")
        )
        if not self.api_key:
            raise ValueError(
                "OpenAI API key not found. Set OPENAI_API_KEY environment variable."
            )
        self.client = OpenAI(api_key=self.api_key)

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
    ) -> str:
        """
        Generate text using LLM.

        Args:
            prompt: User prompt
            system_prompt: Optional system prompt
            temperature: Optional temperature override
            max_tokens: Optional max tokens override

        Returns:
            Generated text
        """
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        try:
            response = self.client.chat.completions.create(
                model=self.settings.model,
                messages=messages,
                temperature=temperature or self.settings.temperature,
                max_tokens=max_tokens or self.settings.max_tokens,
            )
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"LLM generation failed: {str(e)}")

    def generate_structured(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        json_mode: bool = True,
    ) -> Dict:
        """
        Generate structured JSON output.

        Args:
            prompt: User prompt
            system_prompt: Optional system prompt
            json_mode: Whether to use JSON mode

        Returns:
            Parsed JSON response
        """
        import json

        if json_mode:
            system_prompt = (system_prompt or "") + "\n\nRespond with valid JSON only."
            prompt = prompt + "\n\nRespond with valid JSON only."

        response = self.generate(prompt, system_prompt)
        
        # Try to extract JSON from response
        try:
            # Look for JSON in the response
            json_start = response.find("{")
            json_end = response.rfind("}") + 1
            if json_start >= 0 and json_end > json_start:
                json_str = response[json_start:json_end]
                return json.loads(json_str)
            else:
                return json.loads(response)
        except json.JSONDecodeError:
            # If JSON parsing fails, return as text
            return {"content": response}

