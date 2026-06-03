"""
Knowledge base management for storing and retrieving custom knowledge.
Supports document embedding and semantic search.
"""

import json
from typing import List, Dict, Any, Optional
from datetime import datetime
import hashlib


class KnowledgeBase:
    """
    Manages a custom knowledge base for the chatbot.
    """
    
    def __init__(self):
        self.documents: List[Dict] = []
        self.categories: Dict[str, List[int]] = {}
        self.indexed_words: Dict[str, List[int]] = {}
    
    def add_document(self, title: str, content: str, category: str = "general",
                    metadata: Optional[Dict] = None) -> int:
        """
        Add a document to the knowledge base.
        
        Args:
            title: Document title
            content: Document content
            category: Document category
            metadata: Additional metadata
            
        Returns:
            Document ID
        """
        doc_id = len(self.documents)
        
        document = {
            "id": doc_id,
            "title": title,
            "content": content,
            "category": category,
            "created_at": datetime.now().isoformat(),
            "metadata": metadata or {},
            "hash": hashlib.md5(content.encode()).hexdigest()
        }
        
        self.documents.append(document)
        
        # Index by category
        if category not in self.categories:
            self.categories[category] = []
        self.categories[category].append(doc_id)
        
        # Index words
        words = set(content.lower().split())
        for word in words:
            if word not in self.indexed_words:
                self.indexed_words[word] = []
            self.indexed_words[word].append(doc_id)
        
        return doc_id
    
    def search_documents(self, query: str, category: Optional[str] = None,
                        limit: int = 5) -> List[Dict]:
        """
        Search documents by query.
        
        Args:
            query: Search query
            category: Optional category filter
            limit: Maximum results
            
        Returns:
            List of matching documents
        """
        query_words = set(query.lower().split())
        results = []
        
        search_docs = self.documents
        if category:
            search_docs = [self.documents[i] for i in self.categories.get(category, [])]
        
        for doc in search_docs:
            doc_words = set(doc["content"].lower().split())
            overlap = len(query_words & doc_words)
            
            if overlap > 0:
                score = overlap / len(query_words) if query_words else 0
                result = doc.copy()
                result["relevance_score"] = score
                results.append(result)
        
        results.sort(key=lambda x: x["relevance_score"], reverse=True)
        return results[:limit]
    
    def get_category_summary(self, category: str) -> Dict[str, Any]:
        """
        Get summary of documents in a category.
        
        Args:
            category: Category name
            
        Returns:
            Category summary
        """
        docs = [self.documents[i] for i in self.categories.get(category, [])]
        total_content = sum(len(doc["content"]) for doc in docs)
        
        return {
            "category": category,
            "document_count": len(docs),
            "total_characters": total_content,
            "documents": [doc["title"] for doc in docs]
        }
    
    def export_knowledge_base(self) -> str:
        """
        Export knowledge base as JSON.
        
        Returns:
            JSON string
        """
        return json.dumps({
            "documents": self.documents,
            "categories": self.categories
        }, indent=2)
    
    def remove_document(self, doc_id: int) -> bool:
        """
        Remove a document from knowledge base.
        
        Args:
            doc_id: Document ID
            
        Returns:
            True if removed, False if not found
        """
        if 0 <= doc_id < len(self.documents):
            doc = self.documents[doc_id]
            
            # Remove from categories
            if doc["category"] in self.categories:
                self.categories[doc["category"]].remove(doc_id)
            
            # Remove from indexed words
            words = set(doc["content"].lower().split())
            for word in words:
                if word in self.indexed_words:
                    self.indexed_words[word].remove(doc_id)
            
            self.documents[doc_id] = None
            return True
        
        return False
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get knowledge base statistics.
        
        Returns:
            Statistics dictionary
        """
        active_docs = [d for d in self.documents if d is not None]
        
        return {
            "total_documents": len(active_docs),
            "total_categories": len(self.categories),
            "total_characters": sum(len(doc["content"]) for doc in active_docs),
            "indexed_words": len(self.indexed_words),
            "categories": {cat: len(ids) for cat, ids in self.categories.items()}
        }


class FAQ:
    """
    Frequently Asked Questions management.
    """
    
    def __init__(self):
        self.faqs: List[Dict] = []
    
    def add_faq(self, question: str, answer: str, tags: List[str] = None) -> int:
        """
        Add FAQ entry.
        
        Args:
            question: Question text
            answer: Answer text
            tags: List of tags
            
        Returns:
            FAQ ID
        """
        faq_id = len(self.faqs)
        
        self.faqs.append({
            "id": faq_id,
            "question": question,
            "answer": answer,
            "tags": tags or [],
            "created_at": datetime.now().isoformat(),
            "views": 0
        })
        
        return faq_id
    
    def search_faqs(self, query: str, limit: int = 5) -> List[Dict]:
        """
        Search FAQs by query.
        
        Args:
            query: Search query
            limit: Maximum results
            
        Returns:
            List of matching FAQs
        """
        query_words = set(query.lower().split())
        results = []
        
        for faq in self.faqs:
            faq_words = set((faq["question"] + " " + faq["answer"]).lower().split())
            overlap = len(query_words & faq_words)
            
            if overlap > 0:
                score = overlap / len(query_words) if query_words else 0
                result = faq.copy()
                result["relevance_score"] = score
                results.append(result)
        
        results.sort(key=lambda x: x["relevance_score"], reverse=True)
        return results[:limit]
    
    def get_faq_by_tag(self, tag: str) -> List[Dict]:
        """
        Get FAQs by tag.
        
        Args:
            tag: Tag name
            
        Returns:
            List of FAQs with tag
        """
        return [faq for faq in self.faqs if tag in faq["tags"]]
    
    def increment_views(self, faq_id: int) -> None:
        """
        Increment view count for FAQ.
        
        Args:
            faq_id: FAQ ID
        """
        if 0 <= faq_id < len(self.faqs):
            self.faqs[faq_id]["views"] += 1
    
    def get_popular_faqs(self, limit: int = 10) -> List[Dict]:
        """
        Get most viewed FAQs.
        
        Args:
            limit: Number of FAQs to return
            
        Returns:
            List of popular FAQs
        """
        sorted_faqs = sorted(self.faqs, key=lambda x: x["views"], reverse=True)
        return sorted_faqs[:limit]
