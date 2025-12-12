"""
Memory Extraction Module
Extracts user preferences, emotional patterns, and facts from chat messages.
"""

import json
from typing import List, Dict, Any
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class UserMemory:
    """Structured memory representation"""
    preferences: Dict[str, Any]
    emotional_patterns: Dict[str, Any]
    facts: List[str]
    extracted_at: str
    source_mapping: Dict[str, Any]
    confidence_scores: Dict[str, float]


class MemoryExtractor:
    """Extracts structured memory from chat messages"""
    
    def __init__(self, llm_client=None):
        """
        Initialize memory extractor
        
        Args:
            llm_client: LLM client for advanced extraction (optional)
        """
        self.llm_client = llm_client
    
    def extract_memory(self, messages: List[Dict[str, str]]) -> UserMemory:
        """
        Extract memory from chat messages
        
        Args:
            messages: List of message dicts with 'role' and 'content' keys
            
        Returns:
            UserMemory object with extracted information
        """
        # Get user messages with indices
        user_messages_with_idx = [(i, msg) for i, msg in enumerate(messages) if msg.get('role') == 'user']
        user_messages = [msg['content'] for _, msg in user_messages_with_idx]
        full_text = ' '.join(user_messages)
        
        # Extract preferences with source tracking
        preferences, pref_sources = self._extract_preferences(full_text, messages, user_messages_with_idx)
        
        # Extract emotional patterns with source tracking
        emotional_patterns, emotion_sources = self._extract_emotional_patterns(full_text, messages, user_messages_with_idx)
        
        # Extract facts with source tracking
        facts, fact_sources = self._extract_facts(full_text, messages, user_messages_with_idx)
        
        # Build source mapping
        source_mapping = {
            'preferences': pref_sources,
            'emotional_patterns': emotion_sources,
            'facts': fact_sources
        }
        
        # Calculate confidence scores
        confidence_scores = self._calculate_confidence_scores(
            preferences, emotional_patterns, facts, len(user_messages)
        )
        
        return UserMemory(
            preferences=preferences,
            emotional_patterns=emotional_patterns,
            facts=facts,
            extracted_at=datetime.now().isoformat(),
            source_mapping=source_mapping,
            confidence_scores=confidence_scores
        )
    
    def _extract_preferences(self, text: str, messages: List[Dict], user_messages_with_idx: List[tuple]) -> tuple:
        """Extract user preferences"""
        preferences = {
            'communication_style': [],
            'topics_of_interest': [],
            'work_preferences': {},
            'personal_preferences': {}
        }
        
        # Keywords for preference detection
        work_keywords = ['work', 'job', 'career', 'project', 'deadline', 'meeting', 'office']
        personal_keywords = ['hobby', 'music', 'food', 'travel', 'sport', 'game', 'movie']
        
        text_lower = text.lower()
        
        # Communication style
        if any(word in text_lower for word in ['formal', 'professional', 'respectful']):
            preferences['communication_style'].append('formal')
        if any(word in text_lower for word in ['casual', 'relaxed', 'chill']):
            preferences['communication_style'].append('casual')
        if any(word in text_lower for word in ['direct', 'straightforward', 'blunt']):
            preferences['communication_style'].append('direct')
        if any(word in text_lower for word in ['detailed', 'thorough', 'comprehensive']):
            preferences['communication_style'].append('detailed')
        
        # Topics of interest
        topics = []
        if any(word in text_lower for word in ['tech', 'technology', 'coding', 'programming', 'software']):
            topics.append('technology')
        if any(word in text_lower for word in ['art', 'creative', 'design', 'drawing']):
            topics.append('arts')
        if any(word in text_lower for word in ['science', 'research', 'study']):
            topics.append('science')
        if any(word in text_lower for word in ['business', 'startup', 'entrepreneur']):
            topics.append('business')
        preferences['topics_of_interest'] = topics
        
        # Work preferences
        if any(word in text_lower for word in work_keywords):
            preferences['work_preferences']['mentions_work'] = True
            if 'remote' in text_lower or 'wfh' in text_lower:
                preferences['work_preferences']['remote_work'] = True
            if 'team' in text_lower or 'collaborate' in text_lower:
                preferences['work_preferences']['team_oriented'] = True
        
        # Personal preferences
        if any(word in text_lower for word in personal_keywords):
            preferences['personal_preferences']['has_hobbies'] = True
            if 'music' in text_lower:
                preferences['personal_preferences']['likes_music'] = True
            if 'travel' in text_lower:
                preferences['personal_preferences']['likes_travel'] = True
        
        # Track sources
        sources = {}
        for idx, (msg_idx, msg) in enumerate(user_messages_with_idx):
            content_lower = msg['content'].lower()
            
            # Communication style sources
            if any(word in content_lower for word in ['formal', 'professional', 'respectful', 'casual', 'relaxed', 'chill', 'direct', 'straightforward', 'blunt', 'detailed', 'thorough', 'comprehensive']):
                if 'communication_style' not in sources:
                    sources['communication_style'] = []
                sources['communication_style'].append(msg_idx + 1)  # 1-indexed for display
            
            # Topics sources
            if any(word in content_lower for word in ['tech', 'technology', 'coding', 'programming', 'software', 'art', 'creative', 'design', 'science', 'research', 'business', 'startup', 'entrepreneur']):
                if 'topics_of_interest' not in sources:
                    sources['topics_of_interest'] = []
                sources['topics_of_interest'].append(msg_idx + 1)
            
            # Work preferences sources
            if any(word in content_lower for word in work_keywords + ['remote', 'wfh', 'team', 'collaborate']):
                if 'work_preferences' not in sources:
                    sources['work_preferences'] = []
                sources['work_preferences'].append(msg_idx + 1)
            
            # Personal preferences sources
            if any(word in content_lower for word in personal_keywords):
                if 'personal_preferences' not in sources:
                    sources['personal_preferences'] = []
                sources['personal_preferences'].append(msg_idx + 1)
        
        return preferences, sources
    
    def _extract_emotional_patterns(self, text: str, messages: List[Dict], user_messages_with_idx: List[tuple]) -> tuple:
        """Extract emotional patterns"""
        patterns = {
            'dominant_emotions': [],
            'stress_indicators': [],
            'positive_indicators': [],
            'emotional_stability': 'unknown'
        }
        
        text_lower = text.lower()
        
        # Positive emotions
        positive_words = ['happy', 'excited', 'great', 'wonderful', 'amazing', 'love', 'enjoy', 'grateful']
        positive_count = sum(1 for word in positive_words if word in text_lower)
        if positive_count > 2:
            patterns['dominant_emotions'].append('positive')
            patterns['positive_indicators'] = [word for word in positive_words if word in text_lower]
        
        # Stress/anxiety
        stress_words = ['stressed', 'anxious', 'worried', 'overwhelmed', 'pressure', 'deadline', 'tired', 'exhausted']
        stress_count = sum(1 for word in stress_words if word in text_lower)
        if stress_count > 1:
            patterns['dominant_emotions'].append('stressed')
            patterns['stress_indicators'] = [word for word in stress_words if word in text_lower]
        
        # Frustration
        frustration_words = ['frustrated', 'annoyed', 'difficult', 'problem', 'issue', 'stuck']
        if any(word in text_lower for word in frustration_words):
            patterns['dominant_emotions'].append('frustrated')
        
        # Emotional stability assessment
        if stress_count > positive_count:
            patterns['emotional_stability'] = 'needs_support'
        elif positive_count > stress_count:
            patterns['emotional_stability'] = 'stable'
        else:
            patterns['emotional_stability'] = 'mixed'
        
        # Track sources
        sources = {}
        for idx, (msg_idx, msg) in enumerate(user_messages_with_idx):
            content_lower = msg['content'].lower()
            
            # Stress indicators sources
            if any(word in content_lower for word in stress_words):
                if 'stress_indicators' not in sources:
                    sources['stress_indicators'] = []
                sources['stress_indicators'].append(msg_idx + 1)
            
            # Positive indicators sources
            if any(word in content_lower for word in positive_words):
                if 'positive_indicators' not in sources:
                    sources['positive_indicators'] = []
                sources['positive_indicators'].append(msg_idx + 1)
            
            # Dominant emotions sources
            if any(word in content_lower for word in stress_words + positive_words + frustration_words):
                if 'dominant_emotions' not in sources:
                    sources['dominant_emotions'] = []
                sources['dominant_emotions'].append(msg_idx + 1)
        
        return patterns, sources
    
    def _extract_facts(self, text: str, messages: List[Dict], user_messages_with_idx: List[tuple]) -> tuple:
        """Extract factual information worth remembering"""
        facts = []
        
        text_lower = text.lower()
        
        # Name mentions
        if 'my name is' in text_lower or "i'm" in text_lower:
            # Simple extraction - in production, use NER
            facts.append("User's name mentioned in conversation")
        
        # Location mentions
        location_keywords = ['live in', 'from', 'located', 'city', 'country']
        if any(keyword in text_lower for keyword in location_keywords):
            facts.append("User mentioned location information")
        
        # Time-based facts
        if 'today' in text_lower or 'yesterday' in text_lower or 'tomorrow' in text_lower:
            facts.append("User references time-specific events")
        
        # Goals/aspirations
        goal_keywords = ['want to', 'goal', 'aspire', 'dream', 'hope to', 'plan to']
        if any(keyword in text_lower for keyword in goal_keywords):
            facts.append("User mentioned goals or aspirations")
        
        # Skills/expertise
        skill_keywords = ['know', 'expert', 'experienced', 'skilled', 'proficient']
        if any(keyword in text_lower for keyword in skill_keywords):
            facts.append("User mentioned skills or expertise")
        
        # Relationships
        if 'friend' in text_lower or 'family' in text_lower or 'colleague' in text_lower:
            facts.append("User mentioned relationships")
        
        # Track sources
        sources = {}
        for idx, (msg_idx, msg) in enumerate(user_messages_with_idx):
            content_lower = msg['content'].lower()
            
            # Name sources
            if 'my name is' in content_lower or "i'm" in content_lower:
                if 'name' not in sources:
                    sources['name'] = []
                sources['name'].append(msg_idx + 1)
            
            # Location sources
            if any(keyword in content_lower for keyword in ['live in', 'from', 'located', 'city', 'country']):
                if 'location' not in sources:
                    sources['location'] = []
                sources['location'].append(msg_idx + 1)
            
            # Goals sources
            if any(keyword in content_lower for keyword in ['want to', 'goal', 'aspire', 'dream', 'hope to', 'plan to']):
                if 'goals' not in sources:
                    sources['goals'] = []
                sources['goals'].append(msg_idx + 1)
            
            # Skills sources
            if any(keyword in content_lower for keyword in ['know', 'expert', 'experienced', 'skilled', 'proficient']):
                if 'skills' not in sources:
                    sources['skills'] = []
                sources['skills'].append(msg_idx + 1)
            
            # Relationships sources
            if any(word in content_lower for word in ['friend', 'family', 'colleague']):
                if 'relationships' not in sources:
                    sources['relationships'] = []
                sources['relationships'].append(msg_idx + 1)
        
        return facts, sources
    
    def to_dict(self, memory: UserMemory) -> Dict[str, Any]:
        """Convert UserMemory to dictionary"""
        return asdict(memory)
    
    def to_json(self, memory: UserMemory) -> str:
        """Convert UserMemory to JSON string"""
        return json.dumps(asdict(memory), indent=2)
    
    def _calculate_confidence_scores(
        self, 
        preferences: Dict[str, Any], 
        emotional_patterns: Dict[str, Any], 
        facts: List[str],
        message_count: int
    ) -> Dict[str, float]:
        """Calculate confidence scores for each memory category"""
        scores = {}
        
        # Preferences confidence: based on number of detected items
        pref_items = (
            len(preferences.get('communication_style', [])) +
            len(preferences.get('topics_of_interest', [])) +
            len(preferences.get('work_preferences', {})) +
            len(preferences.get('personal_preferences', {}))
        )
        scores['preferences'] = min(0.95, 0.6 + (pref_items * 0.1))
        
        # Emotional patterns confidence: based on indicators found
        emotion_items = (
            len(emotional_patterns.get('dominant_emotions', [])) +
            len(emotional_patterns.get('stress_indicators', [])) +
            len(emotional_patterns.get('positive_indicators', []))
        )
        scores['emotional_patterns'] = min(0.95, 0.5 + (emotion_items * 0.15))
        
        # Facts confidence: based on number of facts and message count
        fact_count = len(facts)
        scores['facts'] = min(0.95, 0.4 + (fact_count * 0.2) + (min(message_count, 10) * 0.02))
        
        return scores

