import os
from typing import Dict, List

class Config:
    EMOTION_MODEL = "bhadresh-savani/distilbert-base-uncased-emotion"
    STORY_MODEL = "gpt2"
    
    SUPPORTED_LANGUAGES = ["en", "hi", "hinglish"]
    DEFAULT_LANGUAGE = "en"
    
    LANGUAGE_NAMES = {
        "en": "English",
        "hi": "Hindi",
        "hinglish": "Hinglish"
    }
    
    LANGUAGE_DETECTION_CONFIDENCE_THRESHOLD = 0.7
    
    MEMORY_FILE = "chat_memory.json"
    
    MAX_STORY_LENGTH = 60
    MIN_STORY_LENGTH = 20
    STORY_TEMPERATURE = 0.8
    STORY_TOP_P = 0.9
    
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    EMOTION_COLORS = {
        "joy": "#FFD700",
        "sadness": "#4682B4",
        "anger": "#FF6347",
        "fear": "#9370DB",
        "love": "#FF69B4",
        "surprise": "#FF8C00",
        "neutral": "#808080"
    }
    
    EMOTION_EMOJIS = {
        "joy": "😊",
        "sadness": "😢",
        "anger": "😠",
        "fear": "😨",
        "love": "❤️",
        "surprise": "😲",
        "neutral": "😐"
    }
    
    LANGUAGE_EMOJIS = {
        "en": "🇬🇧",
        "hi": "🇮🇳",
        "hinglish": "🔤"
    }
    
    FALLBACK_STORIES_EN = {
        "joy": "The sun broke through the clouds, painting the sky in golden hues. A child's laughter echoed through the park, reminding everyone that happiness lives in simple moments.",
        "sadness": "A tiny seed lay in dark soil, waiting. Though surrounded by darkness, it knew that with patience and time, it would reach the light and bloom beautifully.",
        "anger": "The stormy sea raged against the shore, but deep beneath the waves, everything was calm and peaceful. Sometimes we just need to dive deeper to find our inner peace.",
        "fear": "The little bird stood at the edge of the nest, afraid to fly. But when it finally spread its wings, it discovered it was born to soar through the endless sky.",
        "love": "Two trees grew side by side, their roots intertwining beneath the earth. Through storms and sunshine, they stood together, stronger because they were never truly alone.",
        "surprise": "She opened an old book and a pressed flower fell out. It was a gift from years ago, reminding her that beautiful surprises await in unexpected places.",
        "neutral": "The river flowed steadily through the forest, neither rushing nor stopping. It simply moved forward, finding its way around every obstacle with grace and persistence."
    }
    
    FALLBACK_STORIES_HI = {
        "joy": "बादलों के बीच से सूरज निकला और आकाश को सुनहरे रंगों से रंग दिया। पार्क में एक बच्चे की हंसी गूंजी, सबको याद दिलाते हुए कि खुशी छोटी-छोटी चीजों में बसती है।",
        "sadness": "अंधेरी मिट्टी में एक छोटा बीज इंतज़ार कर रहा था। अंधेरे से घिरा होने के बावजूद, वह जानता था कि धैर्य और समय के साथ, वह प्रकाश तक पहुंचेगा और खूबसूरती से खिलेगा।",
        "anger": "तूफानी समुद्र किनारे से टकरा रहा था, लेकिन लहरों के नीचे गहराई में सब कुछ शांत और शांतिपूर्ण था। कभी-कभी हमें अपनी आंतरिक शांति पाने के लिए गहरे उतरने की जरूरत होती है।",
        "fear": "छोटी चिड़िया घोंसले के किनारे खड़ी थी, उड़ने से डरती हुई। लेकिन जब उसने अपने पंख फैलाए, तो उसे पता चला कि वह असीम आकाश में उड़ने के लिए पैदा हुई थी।",
        "love": "दो पेड़ साथ-साथ बढ़े, उनकी जड़ें धरती के नीचे आपस में उलझी हुई थीं। तूफानों और धूप में, वे एक साथ खड़े रहे, मजबूत क्योंकि वे कभी वास्तव में अकेले नहीं थे।",
        "surprise": "उसने एक पुरानी किताब खोली और एक सूखा हुआ फूल गिर गया। यह सालों पहले का उपहार था, उसे याद दिलाते हुए कि खूबसूरत आश्चर्य अप्रत्याशित जगहों पर इंतज़ार करते हैं।",
        "neutral": "नदी जंगल से होकर लगातार बह रही थी, न तो जल्दी में और न ही रुकती हुई। वह बस आगे बढ़ती रही, हर बाधा को अनुग्रह और दृढ़ता के साथ पार करती हुई।"
    }
    
    FALLBACK_STORIES_HINGLISH = {
        "joy": "Badlon ke beech se suraj nikla aur aasman ko sunehre rangon se rang diya. Park mein ek bacche ki hansi goonji, sabko yaad dilaate huye ki khushi chhoti-chhoti cheezon mein basti hai.",
        "sadness": "Andheri mitti mein ek chhota beej intezaar kar raha tha. Andhere se ghira hone ke bawajood, woh janta tha ki dhairya aur samay ke saath, woh prakash tak pahunchega aur khoobsurati se khilega.",
        "anger": "Toofani samundar kinare se takra raha tha, lekin lehron ke neeche gaharayi mein sab kuch shaant aur shaantipurn tha. Kabhi-kabhi humein apni aantarik shaanti paane ke liye gehre utarne ki zarurat hoti hai.",
        "fear": "Chhoti chidiya ghonsle ke kinare khadi thi, udne se darti hui. Lekin jab usne apne pankh failaye, to use pata chala ki woh aseem aakaash mein udne ke liye paida hui thi.",
        "love": "Do ped saath-saath badhe, unki jaden dharti ke neeche aapas mein ulajhi hui thin. Toofanon aur dhoop mein, woh ek saath khade rahe, mazboot kyunki woh kabhi waastav mein akele nahi the.",
        "surprise": "Usne ek purani kitaab kholi aur ek sukha hua phool gir gaya. Yeh saalon pehle ka uphaar tha, use yaad dilaate huye ki khoobsurat aashcharya apratyaashit jagahon par intezaar karte hain.",
        "neutral": "Nadi jungle se hokar lagatar beh rahi thi, na to jaldi mein aur na hi rukti hui. Woh bas aage badhti rahi, har baadha ko anugrah aur dridhata ke saath paar karti hui."
    }
    
    EMOTION_PROMPTS_EN = {
        "joy": "Write a cheerful short story about finding happiness in small moments:",
        "sadness": "Write a comforting story about hope and resilience:",
        "anger": "Write a calming story about finding peace:",
        "fear": "Write a reassuring story about courage and strength:",
        "love": "Write a heartwarming story about connection:",
        "surprise": "Write an exciting short story about wonderful discoveries:",
        "neutral": "Write a thoughtful short story:"
    }
    
    EMOTION_PROMPTS_HI = {
        "joy": "छोटे पलों में खुशी खोजने के बारे में एक खुशहाल कहानी लिखें:",
        "sadness": "आशा और लचीलेपन के बारे में एक सांत्वना देने वाली कहानी लिखें:",
        "anger": "शांति खोजने के बारे में एक शांत करने वाली कहानी लिखें:",
        "fear": "साहस और ताकत के बारे में एक आश्वस्त करने वाली कहानी लिखें:",
        "love": "जुड़ाव के बारे में एक दिल को छू लेने वाली कहानी लिखें:",
        "surprise": "अद्भुत खोजों के बारे में एक रोमांचक कहानी लिखें:",
        "neutral": "एक विचारशील कहानी लिखें:"
    }

class LanguageConfig:
    HINGLISH_PATTERNS = [
        "hai", "hain", "kya", "kaise", "kab", "kyun", "aap", "main", "mujhe",
        "tumhe", "humein", "unhe", "kar", "raha", "rahi", "rahe", "tha", "thi",
        "the", "hoga", "hogi", "honge", "acha", "accha", "theek", "sahi",
        "nahi", "nahin", "mat", "karo", "karo", "karna", "karne", "bahut",
        "bohot", "kaafi", "thoda", "jyada", "zyada", "kam", "pura", "poora"
    ]
    
    HINDI_CHARS_PATTERN = r'[\u0900-\u097F]+'
    
    LANG_DETECT_MIN_LENGTH = 3
