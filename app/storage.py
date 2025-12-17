from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, List, Optional
import threading

@dataclass
class Document:
    id: str
    title: str
    tags: List[str]
    status: str

class InMemoryStore:

    def __init__(self):
        self._docs: Dict[str, Document] = {}
        self._lock = threading.Lock()
        self._counter = 0

    def _next_id(self) -> str:
        
        self._counter += 1
        return f"doc_{self._counter}"

    def upsert(self, doc: Document) -> Document:
        
        self._docs[doc.id] = doc
        return doc

    def create(self, title: str, tags: List[str]) -> Document:
        doc_id = self._next_id()
        
        doc = Document(id=doc_id, title=title, tags=tags, status="NEW")
        return self.upsert(doc)

    def get(self, doc_id: str) -> Optional[Document]:
        return self._docs.get(doc_id)

    def delete(self, doc_id: str) -> bool:
        
        self._docs.pop(doc_id, None)
        return True

    def list(self, tag: Optional[str] = None, status: Optional[str] = None) -> List[Document]:
        docs = list(self._docs.values())
        if tag:
            docs = [d for d in docs if tag in d.tags]
        if status:
            
            docs = [d for d in docs if d.status == status]
        
        return docs

store = InMemoryStore()

