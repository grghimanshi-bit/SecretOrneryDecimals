#!/usr/bin/env python3
"""
CLI Version of Emotionally Adaptive Micro-Story Chatbot
Run this in terminal for command-line interaction
"""

import sys
from chatbot_core import EmotionalChatbot


def print_banner():
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║  Emotionally Adaptive Micro-Story Chatbot (CLI)           ║
    ║  Share your thoughts and receive personalized stories     ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_separator():
    print("─" * 60)


def main():
    print_banner()
    
    chatbot = EmotionalChatbot()
    
    welcome_msg = chatbot.get_welcome_message()
    print(f"\n{welcome_msg}\n")
    print_separator()
    print("Commands: Type 'quit' or 'exit' to end the conversation")
    print_separator()
    
    conversation_count = 0
    
    while True:
        try:
            user_input = input("\n💭 You: ").strip()
            
            if not user_input:
                print("   Please share your thoughts...")
                continue
            
            if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
                print("\n✨ Thank you for sharing. Take care and stay positive!")
                print_separator()
                break
            
            print("\n🤖 Generating your personalized story...\n")
            
            story, emotion = chatbot.chat(user_input)
            
            print(f"📖 Story:\n   {story}\n")
            print(f"🎭 Detected emotion: {emotion.capitalize()}")
            print_separator()
            
            conversation_count += 1
            
        except KeyboardInterrupt:
            print("\n\n✨ Thank you for sharing. Take care and stay positive!")
            print_separator()
            break
        except Exception as e:
            print(f"\n⚠️  Error: {e}")
            print("   Please try again.")
    
    if conversation_count > 0:
        print(f"\n💾 {conversation_count} conversation(s) saved to chat_memory.json")
    
    sys.exit(0)


if __name__ == "__main__":
    main()
