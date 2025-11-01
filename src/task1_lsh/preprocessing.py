"""
Task I.1: Preprocessing and Shingling

This module handles text preprocessing and k-shingling for the LSH pipeline.

Key Concepts:
- k-shingle: A contiguous sequence of k tokens (characters or words)
- Compression: Mapping shingles to integer IDs to save memory
- Set representation: Each document becomes a set of shingle IDs
"""

import re
from typing import Set, Dict, List, Tuple
from collections import defaultdict


class TextPreprocessor:
    """
    Handles email text cleaning and normalization.

    The goal is to:
    1. Extract relevant parts (sender, recipients, subject, body)
    2. Normalize text (lowercase, remove punctuation, etc.)
    3. Prepare clean text for shingling
    """

    def __init__(self):
        pass

    def clean_email(self, raw_text: str) -> str:
        """
        Clean a raw email text.

        Steps to implement:
        1. Convert to lowercase
        2. Remove all punctuation and numbers (keep only a-z and spaces)
        3. Normalize whitespace (replace multiple spaces/newlines with single space)
        4. Strip leading/trailing whitespace

        Args:
            raw_text: Raw email text from the dataset

        Returns:
            Cleaned text string

        TODO: Implement text cleaning logic
        """
        # TODO: Implement preprocessing steps
        # Hint: Use re.sub() for regex-based replacements
        # Hint: str.lower(), str.strip() are useful

        raise NotImplementedError("Implement email cleaning logic")

    def extract_email_parts(self, raw_text: str) -> Dict[str, str]:
        """
        Extract structured parts from email (optional enhancement).

        You might want to extract:
        - Sender
        - Recipients
        - Subject
        - Message body

        This is optional - you can also just use the full text.
        """
        # Optional: Implement if you want more sophisticated preprocessing
        pass


class Shingler:
    """
    Converts cleaned text into k-shingles.

    Two main approaches:
    1. Character shingles: Sliding window over characters (k=2-5)
    2. Word shingles: Sliding window over words (k=1-3)

    Example character shingles (k=3):
    "hello" → {"hel", "ell", "llo"}

    Example word shingles (k=2):
    "hello world today" → {"hello world", "world today"}
    """

    def __init__(self, k: int = 3, mode: str = 'char'):
        """
        Initialize the shingler.

        Args:
            k: Size of shingles
            mode: 'char' for character shingles, 'word' for word shingles
        """
        self.k = k
        self.mode = mode

        if mode not in ['char', 'word']:
            raise ValueError("mode must be 'char' or 'word'")

    def create_shingles(self, text: str) -> Set[str]:
        """
        Create k-shingles from text.

        TODO: Implement shingling logic

        For character shingles (mode='char'):
        - Slide a window of size k over the text
        - Each window is one shingle

        For word shingles (mode='word'):
        - Split text into words
        - Slide a window of size k over words
        - Join words in each window with spaces

        Args:
            text: Cleaned text

        Returns:
            Set of unique shingles (strings)
        """
        # TODO: Implement shingling
        # Hint for char: Use range(len(text) - k + 1)
        # Hint for word: Split text first, then slide window

        raise NotImplementedError("Implement shingling logic")


class ShingleCompressor:
    """
    Maps shingles to integer IDs for memory efficiency.

    Why compress?
    - Shingles are strings (expensive in memory)
    - Integer IDs are much more compact
    - Enables efficient set operations and hashing

    Example:
    "hello" → 0
    "world" → 1
    "hel" → 2
    """

    def __init__(self):
        # Dictionary mapping shingle → integer ID
        self.shingle_to_id: Dict[str, int] = {}
        # Reverse mapping: ID → shingle (useful for debugging)
        self.id_to_shingle: Dict[int, str] = {}
        # Counter for next available ID
        self.next_id: int = 0

    def get_or_create_id(self, shingle: str) -> int:
        """
        Get the ID for a shingle, creating a new one if needed.

        TODO: Implement ID assignment

        Args:
            shingle: The shingle string

        Returns:
            Integer ID for this shingle
        """
        # TODO: Implement get-or-create logic
        # Hint: Check if shingle exists in dictionary
        # If not, assign next_id and increment it

        raise NotImplementedError("Implement shingle compression")

    def compress_shingle_set(self, shingles: Set[str]) -> Set[int]:
        """
        Convert a set of shingles to a set of IDs.

        Args:
            shingles: Set of shingle strings

        Returns:
            Set of shingle IDs
        """
        # TODO: Convert all shingles to IDs
        # Hint: Use get_or_create_id for each shingle

        raise NotImplementedError("Implement set compression")

    def get_vocabulary_size(self) -> int:
        """Return the total number of unique shingles seen."""
        return self.next_id


class DocumentProcessor:
    """
    High-level processor combining all preprocessing steps.

    This orchestrates:
    1. Text cleaning (TextPreprocessor)
    2. Shingling (Shingler)
    3. Compression (ShingleCompressor)

    Usage:
        processor = DocumentProcessor(k=3, mode='char')
        doc_sets = processor.process_documents(email_texts)
    """

    def __init__(self, k: int = 3, mode: str = 'char'):
        self.preprocessor = TextPreprocessor()
        self.shingler = Shingler(k=k, mode=mode)
        self.compressor = ShingleCompressor()

    def process_document(self, raw_text: str) -> Set[int]:
        """
        Process a single document through the full pipeline.

        Args:
            raw_text: Raw email text

        Returns:
            Set of shingle IDs representing this document
        """
        # TODO: Chain the processing steps:
        # 1. Clean the text
        # 2. Create shingles
        # 3. Compress to IDs

        raise NotImplementedError("Implement document processing pipeline")

    def process_documents(self, documents: List[str],
                         show_progress: bool = True) -> List[Set[int]]:
        """
        Process multiple documents.

        Args:
            documents: List of raw email texts
            show_progress: Whether to show progress bar

        Returns:
            List of shingle ID sets, one per document
        """
        from tqdm import tqdm

        results = []
        iterator = tqdm(documents) if show_progress else documents

        for doc in iterator:
            # TODO: Process each document
            # Hint: Call process_document for each doc
            pass

        raise NotImplementedError("Implement batch processing")

    def get_stats(self) -> Dict[str, any]:
        """
        Get statistics about the processed corpus.

        Returns:
            Dictionary with statistics like vocabulary size
        """
        return {
            'vocabulary_size': self.compressor.get_vocabulary_size(),
            'k': self.shingler.k,
            'mode': self.shingler.mode
        }


# Example usage and testing
if __name__ == "__main__":
    # Test with sample emails
    sample_emails = [
        "Hello! How are you today? Let's meet tomorrow.",
        "Hello! How are you? Let's schedule a meeting.",
        "Please review the attached document by tomorrow."
    ]

    print("Testing preprocessing pipeline...")
    print("=" * 60)

    # TODO: Uncomment and test once implemented
    # processor = DocumentProcessor(k=3, mode='char')
    # doc_sets = processor.process_documents(sample_emails, show_progress=False)
    #
    # for i, doc_set in enumerate(doc_sets):
    #     print(f"Document {i}: {len(doc_set)} shingles")
    #
    # print(f"\nVocabulary size: {processor.compressor.get_vocabulary_size()}")
