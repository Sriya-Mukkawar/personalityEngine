# Architecture & Design Documentation

## System Overview

The Personality Engine is a modular system designed to extract user memory from chat conversations and transform AI responses based on different personality types. The architecture emphasizes separation of concerns, extensibility, and structured data handling.

## Core Components

### 1. Memory Extraction Module (`memory_extractor.py`)

**Purpose**: Analyze chat messages to extract structured information about the user.

**Key Classes**:
- `UserMemory`: Dataclass representing structured memory
- `MemoryExtractor`: Main extraction engine

**Extraction Categories**:

1. **Preferences**
   - Communication style (formal, casual, direct, detailed)
   - Topics of interest (technology, arts, science, business)
   - Work preferences (remote work, team orientation)
   - Personal preferences (hobbies, music, travel)

2. **Emotional Patterns**
   - Dominant emotions (positive, stressed, frustrated)
   - Stress indicators (keyword detection)
   - Positive indicators (keyword detection)
   - Emotional stability assessment (stable, needs_support, mixed)

3. **Facts**
   - Name mentions
   - Location information
   - Time-based events
   - Goals/aspirations
   - Skills/expertise
   - Relationships

**Design Decisions**:
- Rule-based approach for reliability and transparency
- Keyword matching for fast processing
- Structured output using dataclasses for type safety
- Extensible design to support future NLP/ML integration

### 2. Personality Engine (`personality_engine.py`)

**Purpose**: Transform base responses into different personality styles.

**Key Classes**:
- `PersonalityType`: Enum for personality types
- `PersonalityEngine`: Transformation engine

**Personality Types**:

1. **Calm Mentor**
   - Supportive and educational
   - Adds encouraging phrases
   - Structures responses for clarity
   - Provides emotional support when stress detected

2. **Witty Friend**
   - Casual and friendly
   - Uses conversational language
   - Adds friendly interjections
   - Removes formal language

3. **Therapist**
   - Reflective and empathetic
   - Uses validation language
   - Asks open-ended questions
   - Acknowledges emotions

**Transformation Strategy**:
- Pattern-based text replacement
- Context-aware modifications based on user memory
- Consistent application of personality traits
- Modular design for easy extension

### 3. Web Application (`app.py`)

**Purpose**: Provide REST API and web interface for the system.

**Endpoints**:
- `GET /`: Main web interface
- `POST /api/extract-memory`: Extract memory from messages
- `POST /api/transform-response`: Transform single response
- `POST /api/demo`: Complete demo workflow
- `GET /api/sample-messages`: Get sample data

**Design Decisions**:
- Flask for simplicity and flexibility
- RESTful API design
- CORS enabled for frontend integration
- JSON-based communication

## Data Flow

```
User Messages
    ↓
Memory Extractor
    ↓
UserMemory (structured)
    ↓
Personality Engine
    ↓
Transformed Response
```

## Memory Structure

```python
UserMemory {
    preferences: {
        communication_style: List[str],
        topics_of_interest: List[str],
        work_preferences: Dict,
        personal_preferences: Dict
    },
    emotional_patterns: {
        dominant_emotions: List[str],
        stress_indicators: List[str],
        positive_indicators: List[str],
        emotional_stability: str
    },
    facts: List[str],
    extracted_at: str (ISO timestamp)
}
```

## Extension Points

### Adding New Personality Types

1. Add enum value to `PersonalityType`
2. Create transformation function in `PersonalityEngine`
3. Register in `personalities` dictionary
4. Update frontend to display new type

### Enhancing Memory Extraction

1. Add new extraction method to `MemoryExtractor`
2. Update `UserMemory` dataclass if needed
3. Integrate with NLP libraries if desired
4. Update frontend to display new data

### Integration with LLM APIs

The system is designed to support LLM integration:

```python
class MemoryExtractor:
    def __init__(self, llm_client=None):
        self.llm_client = llm_client
    
    def extract_memory(self, messages):
        if self.llm_client:
            # Use LLM for advanced extraction
            return self._llm_extract(messages)
        else:
            # Use rule-based extraction
            return self._rule_based_extract(messages)
```

## Testing Strategy

- Unit tests for memory extraction
- Unit tests for personality transformations
- Integration tests for API endpoints
- Manual testing via web interface

## Performance Considerations

- Memory extraction: O(n) where n is number of messages
- Personality transformation: O(m) where m is response length
- No external API calls in current implementation
- Suitable for real-time use

## Security Considerations

- Input validation on all API endpoints
- Error handling to prevent information leakage
- CORS configuration for production
- No sensitive data storage in current implementation

## Future Architecture Enhancements

1. **Database Integration**
   - Store user memories persistently
   - Support multiple users
   - Memory versioning

2. **Caching Layer**
   - Cache extracted memories
   - Cache transformed responses
   - Reduce computation for repeated requests

3. **Message Queue**
   - Async processing for large message sets
   - Background memory updates
   - Real-time updates via WebSockets

4. **Microservices**
   - Separate memory extraction service
   - Separate personality transformation service
   - API gateway for routing

