"""
Test script for Personality Engine system
"""

from memory_extractor import MemoryExtractor
from personality_engine import PersonalityEngine, PersonalityType

# Sample messages
sample_messages = [
    {"role": "user", "content": "Hi, I'm feeling really stressed about my upcoming project deadline."},
    {"role": "user", "content": "I work remotely and sometimes struggle with time management."},
    {"role": "user", "content": "I love technology and coding, but I'm also interested in art and design."},
    {"role": "user", "content": "I prefer casual communication, nothing too formal."},
    {"role": "user", "content": "I've been learning Python and JavaScript for the past year."},
    {"role": "user", "content": "My goal is to become a full-stack developer."},
    {"role": "user", "content": "I enjoy listening to music while I work, especially electronic music."},
    {"role": "user", "content": "I'm from San Francisco and I love the tech scene here."},
    {"role": "user", "content": "Sometimes I get overwhelmed when I have too many tasks at once."},
    {"role": "user", "content": "I prefer working in a team rather than solo projects."},
]

base_response = "You have a lot on your plate right now. Here are some strategies to manage your workload: prioritize tasks, break them into smaller chunks, and take regular breaks."

def test_memory_extraction():
    """Test memory extraction"""
    print("=" * 60)
    print("Testing Memory Extraction")
    print("=" * 60)
    
    extractor = MemoryExtractor()
    memory = extractor.extract_memory(sample_messages)
    
    print("\n📋 Extracted Preferences:")
    print(f"  Communication Style: {memory.preferences['communication_style']}")
    print(f"  Topics of Interest: {memory.preferences['topics_of_interest']}")
    print(f"  Work Preferences: {memory.preferences['work_preferences']}")
    
    print("\n😊 Emotional Patterns:")
    print(f"  Dominant Emotions: {memory.emotional_patterns['dominant_emotions']}")
    print(f"  Emotional Stability: {memory.emotional_patterns['emotional_stability']}")
    print(f"  Stress Indicators: {memory.emotional_patterns['stress_indicators']}")
    
    print("\n📝 Facts:")
    for fact in memory.facts:
        print(f"  - {fact}")
    
    return memory

def test_personality_transformations(memory, extractor):
    """Test personality transformations"""
    print("\n" + "=" * 60)
    print("Testing Personality Transformations")
    print("=" * 60)
    
    engine = PersonalityEngine()
    memory_dict = extractor.to_dict(memory)
    
    print("\n📄 Original Response:")
    print(f"  {base_response}")
    
    personalities = [
        PersonalityType.CALM_MENTOR,
        PersonalityType.WITTY_FRIEND,
        PersonalityType.THERAPIST
    ]
    
    for personality in personalities:
        transformed = engine.transform_response(base_response, personality, memory_dict)
        print(f"\n{personality.value.upper().replace('_', ' ')}:")
        print(f"  {transformed}")

if __name__ == "__main__":
    extractor = MemoryExtractor()
    memory = test_memory_extraction()
    test_personality_transformations(memory, extractor)
    print("\n" + "=" * 60)
    print("✅ All tests completed!")
    print("=" * 60)

