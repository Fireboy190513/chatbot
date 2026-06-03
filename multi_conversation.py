"""
Multi-conversation management for handling multiple parallel conversations.
"""

import json
from typing import List, Dict, Optional, Any
from datetime import datetime
import uuid


class Conversation:
    """
    Represents a single conversation thread.
    """
    
    def __init__(self, title: str = "New Conversation", system_prompt: str = ""):
        self.id = str(uuid.uuid4())
        self.title = title
        self.system_prompt = system_prompt
        self.messages: List[Dict] = []
        self.created_at = datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
        self.tags: List[str] = []
        self.metadata: Dict[str, Any] = {}
    
    def add_message(self, role: str, content: str) -> None:
        """
        Add message to conversation.
        
        Args:
            role: "user" or "assistant"
            content: Message content
        """
        self.messages.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        self.updated_at = datetime.now().isoformat()
    
    def get_messages(self, limit: Optional[int] = None) -> List[Dict]:
        """
        Get messages from conversation.
        
        Args:
            limit: Optional limit on number of messages
            
        Returns:
            List of messages
        """
        if limit:
            return self.messages[-limit:]
        return self.messages
    
    def to_dict(self) -> Dict:
        """
        Convert conversation to dictionary.
        
        Returns:
            Dictionary representation
        """
        return {
            "id": self.id,
            "title": self.title,
            "system_prompt": self.system_prompt,
            "messages": self.messages,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "tags": self.tags,
            "metadata": self.metadata,
            "message_count": len(self.messages)
        }


class ConversationManager:
    """
    Manages multiple conversations.
    """
    
    def __init__(self):
        self.conversations: Dict[str, Conversation] = {}
        self.current_conversation_id: Optional[str] = None
    
    def create_conversation(self, title: str = "New Conversation",
                           system_prompt: str = "") -> str:
        """
        Create a new conversation.
        
        Args:
            title: Conversation title
            system_prompt: System prompt for conversation
            
        Returns:
            Conversation ID
        """
        conversation = Conversation(title, system_prompt)
        self.conversations[conversation.id] = conversation
        self.current_conversation_id = conversation.id
        return conversation.id
    
    def get_conversation(self, conv_id: str) -> Optional[Conversation]:
        """
        Get conversation by ID.
        
        Args:
            conv_id: Conversation ID
            
        Returns:
            Conversation object or None
        """
        return self.conversations.get(conv_id)
    
    def get_current_conversation(self) -> Optional[Conversation]:
        """
        Get current active conversation.
        
        Returns:
            Current conversation or None
        """
        if self.current_conversation_id:
            return self.conversations.get(self.current_conversation_id)
        return None
    
    def switch_conversation(self, conv_id: str) -> bool:
        """
        Switch to a different conversation.
        
        Args:
            conv_id: Conversation ID
            
        Returns:
            True if switch successful, False if conversation not found
        """
        if conv_id in self.conversations:
            self.current_conversation_id = conv_id
            return True
        return False
    
    def list_conversations(self, sort_by: str = "updated_at") -> List[Dict]:
        """
        List all conversations.
        
        Args:
            sort_by: Sort field ("created_at", "updated_at", "title")
            
        Returns:
            List of conversation dictionaries
        """
        convs = [conv.to_dict() for conv in self.conversations.values()]
        
        if sort_by == "created_at":
            convs.sort(key=lambda x: x["created_at"], reverse=True)
        elif sort_by == "updated_at":
            convs.sort(key=lambda x: x["updated_at"], reverse=True)
        elif sort_by == "title":
            convs.sort(key=lambda x: x["title"])
        
        return convs
    
    def delete_conversation(self, conv_id: str) -> bool:
        """
        Delete a conversation.
        
        Args:
            conv_id: Conversation ID
            
        Returns:
            True if deleted, False if not found
        """
        if conv_id in self.conversations:
            del self.conversations[conv_id]
            if self.current_conversation_id == conv_id:
                self.current_conversation_id = None
            return True
        return False
    
    def search_conversations(self, query: str) -> List[Dict]:
        """
        Search conversations by title or content.
        
        Args:
            query: Search query
            
        Returns:
            List of matching conversations
        """
        query_lower = query.lower()
        results = []
        
        for conv in self.conversations.values():
            if query_lower in conv.title.lower():
                results.append(conv.to_dict())
            else:
                for msg in conv.messages:
                    if query_lower in msg["content"].lower():
                        results.append(conv.to_dict())
                        break
        
        return results
    
    def export_conversations(self) -> str:
        """
        Export all conversations as JSON.
        
        Returns:
            JSON string
        """
        data = {
            "conversations": [conv.to_dict() for conv in self.conversations.values()],
            "current_conversation_id": self.current_conversation_id,
            "exported_at": datetime.now().isoformat()
        }
        return json.dumps(data, indent=2)
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get statistics about all conversations.
        
        Returns:
            Statistics dictionary
        """
        total_messages = sum(len(conv.messages) for conv in self.conversations.values())
        total_characters = sum(
            sum(len(msg["content"]) for msg in conv.messages)
            for conv in self.conversations.values()
        )
        
        return {
            "total_conversations": len(self.conversations),
            "total_messages": total_messages,
            "total_characters": total_characters,
            "average_messages_per_conversation": total_messages / len(self.conversations) if self.conversations else 0,
            "average_characters_per_message": total_characters / total_messages if total_messages > 0 else 0
        }
