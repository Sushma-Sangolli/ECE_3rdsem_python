"""
Problem Statement:
Demonstrate Polymorphism in a Document Management System (Simple Version).

1. Create a base class 'Document' with an abstract method 'open_document'.
2. Implement multiple derived classes (PDFDocument, WordDocument, ExcelDocument)
   that open documents differently but use the same method name.
3. Show how the same interface triggers different behaviors depending on document type.
"""

from abc import ABC, abstractmethod

# Abstract base class
class Document(ABC):
    @abstractmethod
    def open_document(self):
        pass

# Derived classes
class PDFDocument(Document):
    def open_document(self):
        print("Opening PDF document with optimized viewer.")

class WordDocument(Document):
    def open_document(self):
        print("Opening Word document in editable mode.")

class ExcelDocument(Document):
    def open_document(self):
        print("Opening Excel document with formulas enabled.")

# Polymorphism in action
documents = [PDFDocument(), WordDocument(), ExcelDocument()]

for doc in documents:
    doc.open_document()
