import json
import os
import logging
from datetime import datetime
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

try:
    from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
    import torch
    MODELS_AVAILABLE = True
except ImportError:
    MODELS_AVAILABLE = False
    logging.warning("transformers or torch not installed. Running in fallback mode.")

from language_handler import LanguageHandler
from config import Config

logging.basicConfig(
    level=logging.INFO,
    format=Config.LOG_FORMAT
)
logger = logging.getLogger(__name__)

class MultilingualEmotionalChatbot:
    def __init__(self, memory_file: str = None):
        self.config = Config()
        self.memory_file = memory_file or self.config.MEMORY_FILE
        self.emotion_classifier = None
        self.story_generator = None
        self.tokenizer = None
        self.language_handler = LanguageHandler()
        
        logger.info("Initializing Multilingual Emotional Chatbot")
        
        if MODELS_AVAILABLE:
            self._load_models()
        else:
            logger.warning("Running in Demo/Fallback Mode")
            print("⚠️  Running in Demo/Fallback Mode")
            print("AI models not available - using keyword-based emotion detection and pre-written stories.")
            print("For full AI functionality, install: pip install torch transformers")
    
    def _load_models(self):
        try:
            logger.info("Loading emotion detection model...")
            print("Loading emotion detection model...")
            self.emotion_classifier = pipeline(
                "text-classification",
                model=self.config.EMOTION_MODEL,
                top_k=1,
                device=-1
            )
            
            logger.info("Loading story generation model...")
            print("Loading story generation model...")
            self.tokenizer = AutoTokenizer.from_pretrained(self.config.STORY_MODEL)
            self.tokenizer.pad_token = self.tokenizer.eos_token
            
            model = AutoModelForCausalLM.from_pretrained(self.config.STORY_MODEL)
            self.story_generator = pipeline(
                "text-generation",
                model=model,
                tokenizer=self.tokenizer,
                device=-1,
                max_new_tokens=self.config.MAX_STORY_LENGTH,
                do_sample=True,
                temperature=self.config.STORY_TEMPERATURE,
                top_p=self.config.STORY_TOP_P,
                pad_token_id=self.tokenizer.eos_token_id
            )
            logger.info("Models loaded successfully!")
            print("Models loaded successfully!\n")
            
        except Exception as e:
            logger.error(f"Error loading models: {e}")
            print(f"Error loading models: {e}")
            print("Models will download automatically on first run if internet is available.")
    
    def detect_emotion(self, text: str, language: str = "en") -> str:
        if not text or not text.strip():
            logger.warning("Empty text provided for emotion detection")
            return "neutral"
        
        english_text = text
        if language != "en":
            try:
                english_text = self.language_handler.translate_to_english(text, language)
                logger.debug(f"Translated for emotion detection: {text[:50]}... -> {english_text[:50]}...")
            except Exception as e:
                logger.error(f"Translation failed for emotion detection: {e}")
                english_text = text
        
        if not self.emotion_classifier:
            return self._detect_emotion_fallback(english_text)
        
        try:
            result = self.emotion_classifier(english_text)[0]
            emotion = result[0]['label']
            logger.info(f"Detected emotion: {emotion} for text: {text[:50]}...")
            return emotion
        except Exception as e:
            logger.error(f"Error detecting emotion: {e}")
            return self._detect_emotion_fallback(english_text)
    
    def _detect_emotion_fallback(self, text: str) -> str:
        text_lower = text.lower()
        
        emotion_keywords = {
            "joy": ["happy", "joy", "excited", "great", "wonderful", "amazing", "love", "awesome", 
                   "fantastic", "celebrate", "glad", "delighted", "cheerful", "pleased", "thrilled",
                   "khush", "khushi", "mast", "badhiya", "shandar"],
            "sadness": ["sad", "unhappy", "depressed", "lonely", "miserable", "down", "blue", 
                       "heartbroken", "crying", "tears", "grief", "sorrow", "melancholy",
                       "dukhi", "udaas", "akela", "rona", "gam"],
            "anger": ["angry", "mad", "furious", "annoyed", "irritated", "frustrated", "rage", 
                     "hate", "disgusted", "outraged", "livid", "bitter",
                     "gussa", "naraz", "pareshan", "chidh", "nafrat"],
            "fear": ["scared", "afraid", "terrified", "anxious", "worried", "nervous", "panic", 
                    "frightened", "fearful", "uneasy", "stress", "dread",
                    "dar", "darr", "ghabra", "chinta", "fikar", "tension"],
            "love": ["love", "adore", "cherish", "affection", "care", "fond", "romantic", 
                    "beloved", "treasure", "appreciate",
                    "pyar", "mohabbat", "pasand", "chahat", "prem"],
            "surprise": ["surprise", "shocked", "amazed", "astonished", "unexpected", "wow", 
                        "incredible", "unbelievable", "stunned",
                        "hairaan", "aashcharya", "chaunk", "hairan"]
        }
        
        emotion_scores = {}
        for emotion, keywords in emotion_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            if score > 0:
                emotion_scores[emotion] = score
        
        if emotion_scores:
            detected_emotion = max(emotion_scores, key=lambda k: emotion_scores[k])
            logger.debug(f"Fallback emotion detection: {detected_emotion}")
            return detected_emotion
        
        return "neutral"
    
    def generate_story(self, emotion: str, user_input: str, language: str = "en") -> str:
        if not self.story_generator:
            return self._get_fallback_story(emotion, language)
        
        emotion_prompts = self.config.EMOTION_PROMPTS_EN
        prompt = emotion_prompts.get(emotion.lower(), emotion_prompts["neutral"])
        
        try:
            result = self.story_generator(
                prompt,
                max_new_tokens=50,
                num_return_sequences=1,
                truncation=True
            )
            
            generated_text = result[0]['generated_text']
            story = generated_text.replace(prompt, "").strip()
            
            sentences = story.split('.')
            story = '. '.join(sentences[:3])
            if story and not story.endswith('.'):
                story += '.'
            
            if len(story) < self.config.MIN_STORY_LENGTH:
                logger.warning("Generated story too short, using fallback")
                story = self._get_fallback_story(emotion, "en")
            
            if language != "en":
                try:
                    story = self.language_handler.translate_from_english(story, language)
                    logger.info(f"Story translated to {language}")
                except Exception as e:
                    logger.error(f"Story translation failed: {e}")
                    story = self._get_fallback_story(emotion, language)
            
            return story
            
        except Exception as e:
            logger.error(f"Error generating story: {e}")
            return self._get_fallback_story(emotion, language)
    
    def _get_fallback_story(self, emotion: str, language: str = "en") -> str:
        if language == "hi":
            fallback_stories = self.config.FALLBACK_STORIES_HI
        elif language == "hinglish":
            fallback_stories = self.config.FALLBACK_STORIES_HINGLISH
        else:
            fallback_stories = self.config.FALLBACK_STORIES_EN
        
        story = fallback_stories.get(emotion.lower(), fallback_stories.get("neutral", ""))
        logger.debug(f"Using fallback story for emotion: {emotion}, language: {language}")
        return story
    
    def load_memory(self) -> List[Dict]:
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                logger.error(f"Error loading memory: {e}")
                return []
        return []
    
    def save_memory(self, user_input: str, emotion: str, story: str, language: str):
        memory = self.load_memory()
        
        interaction = {
            "user_input": user_input,
            "detected_emotion": emotion,
            "detected_language": language,
            "bot_story": story,
            "timestamp": datetime.now().isoformat()
        }
        
        memory.append(interaction)
        
        try:
            with open(self.memory_file, 'w', encoding='utf-8') as f:
                json.dump(memory, f, indent=2, ensure_ascii=False)
            logger.debug("Memory saved successfully")
        except Exception as e:
            logger.error(f"Error saving memory: {e}")
    
    def get_last_emotion(self) -> Optional[str]:
        memory = self.load_memory()
        if memory:
            return memory[-1]["detected_emotion"]
        return None
    
    def get_last_language(self) -> Optional[str]:
        memory = self.load_memory()
        if memory:
            return memory[-1].get("detected_language", "en")
        return None
    
    def get_welcome_message(self, language: str = "en") -> str:
        last_emotion = self.get_last_emotion()
        last_language = self.get_last_language()
        
        if last_emotion:
            if language == "hi":
                welcome = f"वापस स्वागत है! पिछली बार आप {last_emotion} महसूस कर रहे थे। आज आप कैसे हैं?"
            elif language == "hinglish":
                welcome = f"Wapas swagat hai! Pichli baar aap {last_emotion} mehsoos kar rahe the. Aaj aap kaise hain?"
            else:
                welcome = f"Welcome back! Last time you were feeling {last_emotion}. How are you today?"
        else:
            if language == "hi":
                welcome = "भावनात्मक रूप से अनुकूली माइक्रो-स्टोरी चैटबॉट में आपका स्वागत है! अपने विचार साझा करें, और मैं एक व्यक्तिगत कहानी के साथ जवाब दूंगा।"
            elif language == "hinglish":
                welcome = "Emotionally Adaptive Micro-Story Chatbot mein aapka swagat hai! Apne vichar share karein, aur main ek vyaktigat kahani ke saath jawab dunga."
            else:
                welcome = "Welcome to the Multilingual Emotionally Adaptive Micro-Story Chatbot! Share your thoughts in English, Hindi, or Hinglish, and I'll respond with a personalized story in your language."
        
        return welcome
    
    def chat(self, user_input: str) -> Tuple[str, str, str]:
        if not user_input or not user_input.strip():
            logger.warning("Empty user input received")
            return "Please share your thoughts with me.", "neutral", "en"
        
        try:
            detected_language = self.language_handler.detect_language(user_input)
            logger.info(f"Detected language: {detected_language} for input: {user_input[:50]}...")
            
            emotion = self.detect_emotion(user_input, detected_language)
            
            story = self.generate_story(emotion, user_input, detected_language)
            
            self.save_memory(user_input, emotion, story, detected_language)
            
            return story, emotion, detected_language
            
        except Exception as e:
            logger.error(f"Error in chat processing: {e}", exc_info=True)
            fallback_story = self._get_fallback_story("neutral", "en")
            return fallback_story, "neutral", "en"

EmotionalChatbot = MultilingualEmotionalChatbot
