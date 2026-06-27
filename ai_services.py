"""
AI Services Integration - Upgraded with Gemini 3.5 Flash Multimodal Support
Handles Gemini AI for both audio transcription and translation.
"""

import os
import tempfile
import asyncio
import re
import time
from typing import Optional, Dict, List, Union
import streamlit as st
from engine.translator import Translator

try:
    from google import genai
    from google.genai import types
except ImportError:
    genai = None


class AIScriptService:
    def __init__(self, api_keys: List[str], max_rpm: int = 9):
        self.translator = Translator(api_keys=api_keys, max_rpm=max_rpm)
        self.model_name = 'gemini-3.5-flash'

    async def transcribe_audio_gemini(self, audio_file_path: str) -> Optional[str]:
        """
        Transcribe audio file using Gemini 3.5 Flash (Multimodal)
        """
        if not self.translator.api_keys:
            st.error("Gemini API keys are required for transcription.")
            return None
        
        try:
            client = await self.translator._get_next_client()
            if not client:
                return None

            st.info("📤 Uploading audio to Gemini for transcription...")
            
            with open(audio_file_path, "rb") as f:
                audio_bytes = f.read()
            
            prompt = "Please transcribe this audio file accurately in its original language. Provide only the transcript."
            
            response = await asyncio.to_thread(
                client.models.generate_content,
                model=self.model_name,
                contents=[
                    prompt,
                    types.Part.from_bytes(data=audio_bytes, mime_type="audio/mp3")
                ]
            )
            
            if response.text:
                return response.text.strip()
            else:
                st.error("Gemini API returned empty transcript.")
                return None
        except Exception as e:
            st.error(f"Error transcribing audio with Gemini: {str(e)}")
            return None

    async def translate_content(
        self,
        text: str,
        target_language: str,
        custom_prompt: Optional[str] = None
    ) -> Optional[str]:
        """
        Translate the content into the target language accurately.
        """
        if not self.translator.api_keys:
            st.error("Gemini API keys are required for translation.")
            return None
        
        try:
            client = await self.translator._get_next_client()
            if not client:
                return None

            custom_instruction = f"\n\nAdditional instructions: {custom_prompt}" if custom_prompt else ""
            
            prompt = f"""
            You are a professional translator.
            
            Please translate the following content into natural, accurate, and clear {target_language} language:
            
            {text}
            
            Requirements:
            1. Maintain the original meaning and tone of the content.
            2. Use clear and natural {target_language} phrasing.
            3. Ensure the translation is easy to understand for the target audience.
            4. If there are technical terms, provide the most appropriate {target_language} equivalent.{custom_instruction}
            
            Please provide the translated text directly without any preamble or explanation.
            """
            
            response = await asyncio.to_thread(
                client.models.generate_content,
                model=self.model_name,
                contents=prompt
            )
            
            if response.text:
                return response.text.strip()
            else:
                st.error("Gemini API returned empty response.")
                return None
        except Exception as e:
            st.error(f"Error translating content with Gemini: {str(e)}")
            return None

    async def refine_translation(
        self,
        original_text: str,
        refinement_instruction: str
    ) -> Optional[str]:
        """
        Refine or edit translation using Gemini 3.5 Flash
        """
        if not self.translator.api_keys:
            return None
        
        try:
            client = await self.translator._get_next_client()
            if not client: return None

            prompt = f"Refine this translation based on: {refinement_instruction}\n\nContent:\n{original_text}"
            response = await asyncio.to_thread(client.models.generate_content, model=self.model_name, contents=prompt)
            return response.text.strip() if response.text else None
        except Exception as e:
            st.error(f"Error refining translation: {str(e)}")
            return None


def extract_audio_from_video(video_file_path: str) -> Optional[str]:
    """
    Extract audio from video file using moviepy
    """
    try:
        from moviepy.editor import VideoFileClip
        video = VideoFileClip(video_file_path)
        if video.audio is None:
            return None
        audio_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3").name
        video.audio.write_audiofile(audio_path, verbose=False, logger=None)
        video.close()
        return audio_path
    except Exception as e:
        st.error(f"Error extracting audio: {str(e)}")
        return None
