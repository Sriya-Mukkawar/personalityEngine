"""
Flask Web Application for Personality Engine Demo
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from memory_extractor import MemoryExtractor, UserMemory
from personality_engine import PersonalityEngine, PersonalityType
from typing import Dict, Any
import json


def _get_memory_influence(memory: Dict[str, Any], personality: PersonalityType) -> str:
    """Generate a description of how memory influences the transformation"""
    influences = []
    
    emotional_stability = memory.get('emotional_patterns', {}).get('emotional_stability', '')
    stress_indicators = memory.get('emotional_patterns', {}).get('stress_indicators', [])
    topics = memory.get('preferences', {}).get('topics_of_interest', [])
    
    if personality == PersonalityType.CALM_MENTOR:
        if emotional_stability == 'needs_support' or stress_indicators:
            influences.append("Added extra encouragement due to detected stress patterns")
        if topics:
            influences.append(f"Tailored approach considering interests: {', '.join(topics[:2])}")
    
    elif personality == PersonalityType.THERAPIST:
        if stress_indicators:
            influences.append("Added validation phrases due to stress indicators in memory")
        if emotional_stability == 'needs_support':
            influences.append("Enhanced empathy based on emotional stability assessment")
    
    elif personality == PersonalityType.WITTY_FRIEND:
        if topics:
            influences.append(f"Referenced user interests: {', '.join(topics[:2])}")
    
    return "; ".join(influences) if influences else "Memory context applied to personalize response"

app = Flask(__name__)
CORS(app)

# Initialize components
memory_extractor = MemoryExtractor()
personality_engine = PersonalityEngine()

# Sample base responses for demonstration
SAMPLE_BASE_RESPONSES = {
    "default": "I can help you with that. Let me provide some information.",
    "work_stress": "You have a lot on your plate right now. Here are some strategies to manage your workload.",
    "learning": "That's a great question. Here's how you can approach this topic.",
    "problem_solving": "I understand the challenge you're facing. Let's break this down step by step.",
    "emotional_support": "It sounds like you're going through a difficult time. I'm here to help you work through this.",
}


@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')


@app.route('/api/extract-memory', methods=['POST'])
def extract_memory():
    """Extract memory from chat messages"""
    try:
        data = request.json
        messages = data.get('messages', [])
        
        if not messages:
            return jsonify({'error': 'No messages provided'}), 400
        
        # Extract memory
        memory = memory_extractor.extract_memory(messages)
        
        return jsonify({
            'success': True,
            'memory': memory_extractor.to_dict(memory)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/transform-response', methods=['POST'])
def transform_response():
    """Transform response based on personality"""
    try:
        data = request.json
        base_response = data.get('base_response', '')
        personality_str = data.get('personality', 'default')
        user_memory = data.get('user_memory', {})
        
        if not base_response:
            return jsonify({'error': 'No base response provided'}), 400
        
        # Convert string to PersonalityType
        personality_map = {
            'default': PersonalityType.DEFAULT,
            'calm_mentor': PersonalityType.CALM_MENTOR,
            'witty_friend': PersonalityType.WITTY_FRIEND,
            'therapist': PersonalityType.THERAPIST,
        }
        
        personality = personality_map.get(personality_str.lower(), PersonalityType.DEFAULT)
        
        # Transform response
        transformed = personality_engine.transform_response(
            base_response, 
            personality, 
            user_memory
        )
        
        diff_info = personality_engine.get_diff_changes(base_response, transformed)
        prompt = personality_engine.get_personality_prompt(personality, base_response, user_memory)
        memory_influence = _get_memory_influence(user_memory, personality)
        
        return jsonify({
            'success': True,
            'original': base_response,
            'transformed': transformed,
            'personality': personality_str,
            'personality_description': personality_engine.get_personality_description(personality),
            'prompt': prompt,
            'diff': diff_info,
            'memory_influence': memory_influence
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/demo', methods=['POST'])
def demo():
    """Complete demo: extract memory and show transformations"""
    try:
        data = request.json
        messages = data.get('messages', [])
        base_response = data.get('base_response', SAMPLE_BASE_RESPONSES['default'])
        
        if not messages:
            return jsonify({'error': 'No messages provided'}), 400
        
        # Extract memory
        memory = memory_extractor.extract_memory(messages)
        memory_dict = memory_extractor.to_dict(memory)
        
        # Get transformations for all personalities
        results = {
            'original': base_response,
            'memory': memory_dict,
            'transformations': {}
        }
        
        for personality_type in [PersonalityType.CALM_MENTOR, PersonalityType.WITTY_FRIEND, PersonalityType.THERAPIST]:
            transformed = personality_engine.transform_response(
                base_response,
                personality_type,
                memory_dict
            )
            diff_info = personality_engine.get_diff_changes(base_response, transformed)
            prompt = personality_engine.get_personality_prompt(personality_type, base_response, memory_dict)
            
            # Show memory influence
            memory_influence = _get_memory_influence(memory_dict, personality_type)
            
            results['transformations'][personality_type.value] = {
                'response': transformed,
                'description': personality_engine.get_personality_description(personality_type),
                'prompt': prompt,  # Now returns a dict
                'diff': diff_info,
                'memory_influence': memory_influence
            }
        
        return jsonify({
            'success': True,
            'results': results
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/sample-messages', methods=['GET'])
def get_sample_messages():
    """Get sample chat messages for testing"""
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
        {"role": "user", "content": "I'm excited about AI and machine learning, it's fascinating!"},
        {"role": "user", "content": "I struggle with imposter syndrome sometimes, especially when learning new things."},
        {"role": "user", "content": "I like to travel when I can, it helps me recharge."},
        {"role": "user", "content": "I'm more of a night owl, I do my best work in the evenings."},
        {"role": "user", "content": "I find it helpful when people break things down into steps."},
        {"role": "user", "content": "I'm currently working on a personal project using React and Node.js."},
        {"role": "user", "content": "I appreciate direct feedback, but delivered in a supportive way."},
        {"role": "user", "content": "I've been feeling more confident lately about my coding skills."},
        {"role": "user", "content": "I enjoy reading tech blogs and staying updated with industry trends."},
        {"role": "user", "content": "I'm planning to attend a tech conference next month."},
        {"role": "user", "content": "I sometimes procrastinate when tasks seem too big or complex."},
        {"role": "user", "content": "I prefer video calls over text chat for important discussions."},
        {"role": "user", "content": "I'm interested in startup culture and entrepreneurship."},
        {"role": "user", "content": "I like when people acknowledge my progress, it motivates me."},
        {"role": "user", "content": "I'm trying to balance work and personal life better."},
        {"role": "user", "content": "I find meditation helpful for managing stress."},
        {"role": "user", "content": "I'm working on improving my public speaking skills."},
        {"role": "user", "content": "I enjoy collaborating with other developers on open source projects."},
        {"role": "user", "content": "I'm considering switching to a new framework, but I'm hesitant."},
        {"role": "user", "content": "I appreciate when people take time to explain things thoroughly."},
    ]
    
    return jsonify({
        'success': True,
        'messages': sample_messages,
        'count': len(sample_messages)
    })


if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5001))
    debug = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    app.run(debug=debug, host='0.0.0.0', port=port)

