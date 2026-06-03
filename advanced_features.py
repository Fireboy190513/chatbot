"""
Advanced features for the chatbot application.
Includes conversation memory, context management, and intelligent response handling.
"""

import json
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
from collections import defaultdict
import hashlib


class ConversationMemory:
    """
    Manages long-term conversation memory with clustering and context retrieval.
    Helps maintain context across multiple turns and conversations.
    """
    
    def __init__(self, max_memory_items: int = 100):
        self.memories: List[Dict] = []
        self.max_items = max_memory_items
        self.topics: Dict[str, List[int]] = defaultdict(list)
    
    def add_memory(self, user_input: str, bot_response: str, topic: str = "general") -> None:
        """
        Add a memory item to the store.
        
        Args:
            user_input: User's message
            bot_response: Bot's response
            topic: Topic or category of the conversation
        """
        memory_item = {
            "id": len(self.memories),
            "timestamp": datetime.now().isoformat(),
            "user_input": user_input,
            "bot_response": bot_response,
            "topic": topic,
            "relevance_score": 1.0
        }
        
        self.memories.append(memory_item)
        self.topics[topic].append(len(self.memories) - 1)
        
        # Keep only recent memories if exceeding limit
        if len(self.memories) > self.max_items:
            old_memory = self.memories.pop(0)
            self.topics[old_memory["topic"]].remove(0)
    
    def get_relevant_memories(self, query: str, limit: int = 5, topic: Optional[str] = None) -> List[Dict]:
        """
        Retrieve relevant memories based on query similarity.
        
        Args:
            query: Search query
            limit: Maximum number of memories to return
            topic: Optional topic filter
            
        Returns:
            List of relevant memory items
        """
        query_words = set(query.lower().split())
        relevant = []
        
        search_pool = self.memories
        if topic and topic in self.topics:
            search_pool = [self.memories[i] for i in self.topics[topic]]
        
        for memory in search_pool:
            memory_words = set((memory["user_input"] + " " + memory["bot_response"]).lower().split())
            overlap = len(query_words & memory_words)
            
            if overlap > 0:
                memory_copy = memory.copy()
                memory_copy["similarity_score"] = overlap / len(query_words)
                relevant.append(memory_copy)
        
        relevant.sort(key=lambda x: x["similarity_score"], reverse=True)
        return relevant[:limit]
    
    def clear_old_memories(self, days: int = 30) -> int:
        """
        Clear memories older than specified days.
        
        Args:
            days: Number of days to keep
            
        Returns:
            Number of memories removed
        """
        cutoff_date = datetime.now() - timedelta(days=days)
        removed = 0
        
        self.memories = [
            m for m in self.memories
            if datetime.fromisoformat(m["timestamp"]) > cutoff_date
        ]
        
        # Rebuild topics index
        self.topics = defaultdict(list)
        for idx, memory in enumerate(self.memories):
            self.topics[memory["topic"]].append(idx)
        
        return removed
    
    def export_memories(self) -> str:
        """
        Export memories as JSON string.
        
        Returns:
            JSON string of all memories
        """
        return json.dumps(self.memories, indent=2)
    
    def get_summary(self) -> Dict[str, Any]:
        """
        Get summary statistics of memories.
        
        Returns:
            Dictionary with memory statistics
        """
        return {
            "total_memories": len(self.memories),
            "topics": dict(self.topics),
            "oldest_memory": self.memories[0]["timestamp"] if self.memories else None,
            "newest_memory": self.memories[-1]["timestamp"] if self.memories else None,
            "topic_distribution": {k: len(v) for k, v in self.topics.items()}
        }


class ConversationAnalytics:
    """
    Analyzes conversation patterns and provides insights.
    """
    
    def __init__(self):
        self.messages_count = 0
        self.total_characters = 0
        self.topics_discussed = defaultdict(int)
        self.user_satisfaction_scores = []
        self.response_times = []
    
    def record_message(self, content: str, role: str, topic: str = "general", 
                       response_time: float = 0.0, satisfaction: float = 5.0) -> None:
        """
        Record a message for analytics.
        
        Args:
            content: Message content
            role: User or assistant
            topic: Message topic
            response_time: Time taken for response (in seconds)
            satisfaction: User satisfaction score (1-5)
        """
        self.messages_count += 1
        self.total_characters += len(content)
        self.topics_discussed[topic] += 1
        self.response_times.append(response_time)
        self.user_satisfaction_scores.append(satisfaction)
    
    def get_analytics_summary(self) -> Dict[str, Any]:
        """
        Get comprehensive analytics summary.
        
        Returns:
            Dictionary with analytics data
        """
        avg_response_time = sum(self.response_times) / len(self.response_times) if self.response_times else 0
        avg_satisfaction = sum(self.user_satisfaction_scores) / len(self.user_satisfaction_scores) if self.user_satisfaction_scores else 5.0
        
        return {
            "total_messages": self.messages_count,
            "total_characters": self.total_characters,
            "average_message_length": self.total_characters / self.messages_count if self.messages_count > 0 else 0,
            "topics_discussed": dict(self.topics_discussed),
            "average_response_time": round(avg_response_time, 3),
            "average_satisfaction": round(avg_satisfaction, 2),
            "most_discussed_topic": max(self.topics_discussed, key=self.topics_discussed.get) if self.topics_discussed else "general"
        }
    
    def get_conversation_quality_score(self) -> float:
        """
        Calculate overall conversation quality score (0-100).
        
        Returns:
            Quality score
        """
        if not self.user_satisfaction_scores:
            return 0.0
        
        satisfaction_score = (sum(self.user_satisfaction_scores) / (len(self.user_satisfaction_scores) * 5)) * 100
        engagement_score = min((self.messages_count / 100) * 100, 100)
        quality_score = (satisfaction_score * 0.7) + (engagement_score * 0.3)
        
        return round(quality_score, 2)


class ContextManager:
    """
    Manages conversation context and provides intelligent context window management.
    """
    
    def __init__(self, max_context_messages: int = 20):
        self.max_context = max_context_messages
        self.context_stack: List[Dict] = []
    
    def add_context(self, key: str, value: Any, priority: int = 1) -> None:
        """
        Add context information.
        
        Args:
            key: Context key
            value: Context value
            priority: Priority level (higher = keep longer)
        """
        self.context_stack.append({
            "key": key,
            "value": value,
            "priority": priority,
            "timestamp": datetime.now().isoformat()
        })
    
    def get_context(self, key: str) -> Optional[Any]:
        """
        Retrieve context by key.
        
        Args:
            key: Context key
            
        Returns:
            Context value or None
        """
        for item in reversed(self.context_stack):
            if item["key"] == key:
                return item["value"]
        return None
    
    def get_all_context(self) -> Dict[str, Any]:
        """
        Get all current context as dictionary.
        
        Returns:
            Dictionary of all context items
        """
        return {item["key"]: item["value"] for item in self.context_stack}
    
    def clear_context(self, key: Optional[str] = None) -> None:
        """
        Clear context items.
        
        Args:
            key: Specific key to clear, or None to clear all
        """
        if key:
            self.context_stack = [item for item in self.context_stack if item["key"] != key]
        else:
            self.context_stack = []
    
    def optimize_context_window(self, messages: List[Dict]) -> List[Dict]:
        """
        Optimize messages to fit within context window, keeping most relevant.
        
        Args:
            messages: List of messages
            
        Returns:
            Optimized message list
        """
        if len(messages) <= self.max_context:
            return messages
        
        # Keep first message (system), last N messages, and high-priority messages
        optimized = []
        
        if messages:
            optimized.append(messages[0])  # First message
        
        optimized.extend(messages[-(self.max_context - 1):])  # Last N messages
        
        return optimized


class ResponseRanker:
    """
    Ranks and scores different response options.
    """
    
    @staticmethod
    def calculate_relevance_score(response: str, query: str) -> float:
        """
        Calculate relevance score between response and query.
        
        Args:
            response: Response text
            query: Query text
            
        Returns:
            Relevance score (0-1)
        """
        query_words = set(query.lower().split())
        response_words = set(response.lower().split())
        
        if not query_words:
            return 0.0
        
        overlap = len(query_words & response_words)
        return overlap / len(query_words)
    
    @staticmethod
    def calculate_length_score(response: str, target_length: int = 200) -> float:
        """
        Score response based on length (penalize very short or very long).
        
        Args:
            response: Response text
            target_length: Target response length
            
        Returns:
            Length score (0-1)
        """
        actual_length = len(response)
        
        if actual_length == 0:
            return 0.0
        
        if actual_length < target_length / 2:
            return actual_length / (target_length / 2) * 0.8
        elif actual_length > target_length * 2:
            return max(0.5, 1.0 - (actual_length - target_length * 2) / (target_length * 2))
        else:
            return 1.0
    
    @staticmethod
    def calculate_overall_score(response: str, query: str, 
                               relevance_weight: float = 0.6,
                               length_weight: float = 0.4) -> float:
        """
        Calculate overall response quality score.
        
        Args:
            response: Response text
            query: Query text
            relevance_weight: Weight for relevance (0-1)
            length_weight: Weight for length (0-1)
            
        Returns:
            Overall score (0-1)
        """
        relevance = ResponseRanker.calculate_relevance_score(response, query)
        length = ResponseRanker.calculate_length_score(response)
        
        overall = (relevance * relevance_weight) + (length * length_weight)
        return round(overall, 3)
