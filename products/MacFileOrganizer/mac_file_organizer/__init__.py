"""
MacFileOrganizer - macOS智能文件整理工具
"""

__version__ = "1.0.0"
__author__ = "AI-Earning-Project Team"
__email__ = "contact@ai-earning-project.com"

from .organizer import FileOrganizer
from .scanner import FileScanner
from .classifier import FileClassifier
from .rules_engine import RulesEngine
from .ai_analyzer import AIAnalyzer

__all__ = [
    "FileOrganizer",
    "FileScanner", 
    "FileClassifier",
    "RulesEngine",
    "AIAnalyzer"
]