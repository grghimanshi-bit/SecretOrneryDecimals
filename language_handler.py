import re
import logging
from typing import Tuple, Optional
from functools import lru_cache
import warnings
warnings.filterwarnings('ignore')

try:
    from langdetect import detect, DetectorFactory, LangDetectException
    DetectorFactory.seed = 0
    LANGDETECT_AVAILABLE = True
except ImportError:
    LANGDETECT_AVAILABLE = False
    logging.warning("langdetect not available. Language detection will be limited.")

try:
    from deep_translator import GoogleTranslator
    TRANSLATOR_AVAILABLE = True
except ImportError:
    TRANSLATOR_AVAILABLE = False
    logging.warning("deep_translator not available. Translation will be limited.")

try:
    from indic_transliteration import sanscript
    from indic_transliteration.sanscript import transliterate
    INDIC_TRANS_AVAILABLE = True
except ImportError:
    INDIC_TRANS_AVAILABLE = False
    logging.warning("indic_transliteration not available. Hinglish conversion will be limited.")

from config import Config, LanguageConfig

logger = logging.getLogger(__name__)

class LanguageHandler:
    def __init__(self):
        self.config = Config()
        self.lang_config = LanguageConfig()
        self.translator_cache = {}
        
        if TRANSLATOR_AVAILABLE:
            try:
                self.en_to_hi_translator = GoogleTranslator(source='en', target='hi')
                self.hi_to_en_translator = GoogleTranslator(source='hi', target='en')
                logger.info("Translation service initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize translators: {e}")
                self.en_to_hi_translator = None
                self.hi_to_en_translator = None
        else:
            self.en_to_hi_translator = None
            self.hi_to_en_translator = None
    
    def detect_language(self, text: str) -> str:
        if not text or len(text.strip()) < self.lang_config.LANG_DETECT_MIN_LENGTH:
            return self.config.DEFAULT_LANGUAGE
        
        text_clean = text.strip()
        
        if self._is_hindi(text_clean):
            return "hi"
        
        if self._is_hinglish(text_clean):
            return "hinglish"
        
        if LANGDETECT_AVAILABLE:
            try:
                detected = detect(text_clean)
                if detected == "hi":
                    if self._contains_devanagari(text_clean):
                        return "hi"
                    else:
                        return "hinglish"
                elif detected == "en":
                    if self._is_hinglish(text_clean):
                        return "hinglish"
                    return "en"
                else:
                    return "en"
            except LangDetectException as e:
                logger.warning(f"Language detection failed: {e}")
                return self._fallback_language_detection(text_clean)
        else:
            return self._fallback_language_detection(text_clean)
    
    def _is_hindi(self, text: str) -> bool:
        return bool(re.search(self.lang_config.HINDI_CHARS_PATTERN, text))
    
    def _contains_devanagari(self, text: str) -> bool:
        return bool(re.search(self.lang_config.HINDI_CHARS_PATTERN, text))
    
    def _is_hinglish(self, text: str) -> bool:
        text_lower = text.lower()
        hinglish_word_count = sum(
            1 for pattern in self.lang_config.HINGLISH_PATTERNS 
            if pattern in text_lower
        )
        words = text_lower.split()
        if len(words) == 0:
            return False
        hinglish_ratio = hinglish_word_count / len(words)
        return hinglish_ratio > 0.2
    
    def _fallback_language_detection(self, text: str) -> str:
        if self._is_hindi(text):
            return "hi"
        elif self._is_hinglish(text):
            return "hinglish"
        else:
            return "en"
    
    @lru_cache(maxsize=1000)
    def translate_to_english(self, text: str, source_lang: str) -> str:
        if source_lang == "en":
            return text
        
        if not text or not text.strip():
            return text
        
        try:
            if source_lang == "hi" and self.hi_to_en_translator:
                translated = self.hi_to_en_translator.translate(text)
                logger.debug(f"Translated from Hindi to English: {text[:50]}...")
                return translated
            elif source_lang == "hinglish":
                if INDIC_TRANS_AVAILABLE:
                    try:
                        hindi_text = transliterate(text, sanscript.ITRANS, sanscript.DEVANAGARI)
                        if self.hi_to_en_translator:
                            translated = self.hi_to_en_translator.translate(hindi_text)
                            logger.debug(f"Translated Hinglish to English: {text[:50]}...")
                            return translated
                    except Exception as e:
                        logger.warning(f"Hinglish to English translation failed: {e}")
                        return text
                else:
                    return text
            else:
                return text
        except Exception as e:
            logger.error(f"Translation to English failed: {e}")
            return text
    
    @lru_cache(maxsize=1000)
    def translate_from_english(self, text: str, target_lang: str) -> str:
        if target_lang == "en":
            return text
        
        if not text or not text.strip():
            return text
        
        try:
            if target_lang == "hi" and self.en_to_hi_translator:
                translated = self.en_to_hi_translator.translate(text)
                logger.debug(f"Translated from English to Hindi: {text[:50]}...")
                return translated
            elif target_lang == "hinglish":
                if self.en_to_hi_translator and INDIC_TRANS_AVAILABLE:
                    try:
                        hindi_text = self.en_to_hi_translator.translate(text)
                        hinglish_text = transliterate(hindi_text, sanscript.DEVANAGARI, sanscript.ITRANS)
                        logger.debug(f"Translated from English to Hinglish: {text[:50]}...")
                        return hinglish_text
                    except Exception as e:
                        logger.warning(f"English to Hinglish translation failed: {e}")
                        return text
                else:
                    return text
            else:
                return text
        except Exception as e:
            logger.error(f"Translation from English failed: {e}")
            return text
    
    def get_language_info(self, lang_code: str) -> Tuple[str, str]:
        lang_name = self.config.LANGUAGE_NAMES.get(lang_code, "Unknown")
        lang_emoji = self.config.LANGUAGE_EMOJIS.get(lang_code, "🌐")
        return lang_name, lang_emoji
    
    def clear_cache(self):
        self.translate_to_english.cache_clear()
        self.translate_from_english.cache_clear()
        logger.info("Translation cache cleared")
