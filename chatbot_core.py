import json
import os
from datetime import datetime
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')

try:
    from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
    import torch
    MODELS_AVAILABLE = True
except ImportError:
    MODELS_AVAILABLE = False
    print("Warning: transformers or torch not installed. Install with: pip install transformers torch")


class EmotionalChatbot:
    def __init__(self, memory_file: str = "chat_memory.json"):
        self.memory_file = memory_file
        self.emotion_classifier = None
        self.story_generator = None
        self.tokenizer = None
        
        if MODELS_AVAILABLE:
            self._load_models()
        else:
            print("⚠️  Running in Demo/Fallback Mode")
            print("AI models not available - using keyword-based emotion detection and pre-written stories.")
            print("For full AI functionality, install: pip install torch transformers")
    
    def _load_models(self):
        try:
            print("Loading emotion detection model...")
            self.emotion_classifier = pipeline(
                "text-classification",
                model="bhadresh-savani/distilbert-base-uncased-emotion",
                top_k=1,
                device=-1
            )
            
            print("Loading story generation model...")
            model_name = "gpt2"
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.tokenizer.pad_token = self.tokenizer.eos_token
            
            model = AutoModelForCausalLM.from_pretrained(model_name)
            self.story_generator = pipeline(
                "text-generation",
                model=model,
                tokenizer=self.tokenizer,
                device=-1,
                max_new_tokens=60,
                do_sample=True,
                temperature=0.8,
                top_p=0.9,
                pad_token_id=self.tokenizer.eos_token_id
            )
            print("Models loaded successfully!\n")
            
        except Exception as e:
            print(f"Error loading models: {e}")
            print("Models will download automatically on first run if internet is available.")
    
    def detect_emotion(self, text: str) -> str:
        if not self.emotion_classifier:
            return self._detect_emotion_fallback(text)
        
        try:
            result = self.emotion_classifier(text)[0]
            emotion = result[0]['label']
            return emotion
        except Exception as e:
            print(f"Error detecting emotion: {e}")
            return self._detect_emotion_fallback(text)
    
    def _detect_emotion_fallback(self, text: str) -> str:
        """Keyword-based emotion detection when AI models aren't available."""
        text_lower = text.lower()
        
        emotion_keywords = {
            "joy": ["happy", "joy", "excited", "great", "wonderful", "amazing", "love", "awesome", 
                   "fantastic", "celebrate", "glad", "delighted", "cheerful", "pleased", "thrilled"],
            "sadness": ["sad", "unhappy", "depressed", "lonely", "miserable", "down", "blue", 
                       "heartbroken", "crying", "tears", "grief", "sorrow", "melancholy"],
            "anger": ["angry", "mad", "furious", "annoyed", "irritated", "frustrated", "rage", 
                     "hate", "disgusted", "outraged", "livid", "bitter"],
            "fear": ["scared", "afraid", "terrified", "anxious", "worried", "nervous", "panic", 
                    "frightened", "fearful", "uneasy", "stress", "dread"],
            "love": ["love", "adore", "cherish", "affection", "care", "fond", "romantic", 
                    "beloved", "treasure", "appreciate"],
            "surprise": ["surprise", "shocked", "amazed", "astonished", "unexpected", "wow", 
                        "incredible", "unbelievable", "stunned"]
        }
        
        emotion_scores = {}
        for emotion, keywords in emotion_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            if score > 0:
                emotion_scores[emotion] = score
        
        if emotion_scores:
            detected_emotion = max(emotion_scores, key=emotion_scores.get)
            return detected_emotion
        
        return "neutral"
    
    def generate_story(self, emotion: str, user_input: str) -> str:
        if not self.story_generator:
            return self._get_fallback_story(emotion)
        
        emotion_prompts = {
            "joy": "Write a cheerful short story about finding happiness in small moments:",
            "sadness": "Write a comforting story about hope and resilience:",
            "anger": "Write a calming story about finding peace:",
            "fear": "Write a reassuring story about courage and strength:",
            "love": "Write a heartwarming story about connection:",
            "surprise": "Write an exciting short story about wonderful discoveries:",
            "neutral": "Write a thoughtful short story:"
        }
        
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
            
            if len(story) < 20:
                story = self._get_fallback_story(emotion)
            
            return story
            
        except Exception as e:
            print(f"Error generating story: {e}")
            return self._get_fallback_story(emotion)
    
    def _get_fallback_story(self, emotion: str) -> str:
        fallback_stories = {
            "joy": "The sun broke through the clouds, painting the sky in golden hues. A child's laughter echoed through the park, reminding everyone that happiness lives in simple moments.",
            "sadness": "A tiny seed lay in dark soil, waiting. Though surrounded by darkness, it knew that with patience and time, it would reach the light and bloom beautifully.",
            "anger": "The stormy sea raged against the shore, but deep beneath the waves, everything was calm and peaceful. Sometimes we just need to dive deeper to find our inner peace.",
            "fear": "The little bird stood at the edge of the nest, afraid to fly. But when it finally spread its wings, it discovered it was born to soar through the endless sky.",
            "love": "Two trees grew side by side, their roots intertwining beneath the earth. Through storms and sunshine, they stood together, stronger because they were never truly alone.",
            "surprise": "She opened an old book and a pressed flower fell out. It was a gift from years ago, reminding her that beautiful surprises await in unexpected places.",
            "neutral": "The river flowed steadily through the forest, neither rushing nor stopping. It simply moved forward, finding its way around every obstacle with grace and persistence."
        }
        
        return fallback_stories.get(emotion.lower(), fallback_stories["neutral"])
    
    def load_memory(self) -> List[Dict]:
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_memory(self, user_input: str, emotion: str, story: str):
        memory = self.load_memory()
        
        interaction = {
            "user_input": user_input,
            "detected_emotion": emotion,
            "bot_story": story,
            "timestamp": datetime.now().isoformat()
        }
        
        memory.append(interaction)
        
        try:
            with open(self.memory_file, 'w') as f:
                json.dump(memory, f, indent=2)
        except Exception as e:
            print(f"Error saving memory: {e}")
    
    def get_last_emotion(self) -> str:
        memory = self.load_memory()
        if memory:
            return memory[-1]["detected_emotion"]
        return None
    
    def get_welcome_message(self) -> str:
        last_emotion = self.get_last_emotion()
        if last_emotion:
            return f"Welcome back! Last time you were feeling {last_emotion}. How are you today?"
        return "Welcome to the Emotionally Adaptive Micro-Story Chatbot! Share your thoughts, and I'll respond with a personalized story."
    
    def chat(self, user_input: str) -> Tuple[str, str]:
        emotion = self.detect_emotion(user_input)
        story = self.generate_story(emotion, user_input)
        
        self.save_memory(user_input, emotion, story)
        
        return story, emotion
