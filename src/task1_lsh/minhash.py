"""
Task I.2: MinHashing Signature Matrix

This module implements MinHashing to create compact signatures for documents.

Key Concepts:
- MinHash: A probabilistic technique to estimate Jaccard similarity
- Signature: A compact representation of a document's shingle set
- Universal Hashing: h(x) = (a*x + b) mod p
- Property: P(sig_A[i] == sig_B[i]) = Jaccard_similarity(A, B)

The signature matrix has:
- m rows (one per hash function)
- n columns (one per document)
"""

import numpy as np
from typing import Set, List, Tuple
import random


class MinHasher:
    """
    Generates MinHash signatures for documents.

    How MinHash works:
    1. Create m random hash functions h₁, h₂, ..., hₘ
    2. For each document D and hash function hᵢ:
       signature[i] = min(hᵢ(x) for x in D)
    3. Result: Each document → m-dimensional signature vector

    Why it works:
    The probability that signature_A[i] == signature_B[i] equals
    the Jaccard similarity of documents A and B!
    """

    def __init__(self, num_hashes: int = 100, seed: int = 42):
        """
        Initialize the MinHasher.

        Args:
            num_hashes: Number of hash functions (m)
            seed: Random seed for reproducibility
        """
        self.num_hashes = num_hashes
        self.seed = seed

        # Hash function parameters
        self.hash_functions = []

        # Large prime for hash function
        # TODO: Find a large prime number for universal hashing
        # Hint: Should be larger than expected vocabulary size
        # Example: 2^31 - 1 = 2147483647 is a Mersenne prime
        self.prime = None  # TODO: Set a large prime

        # Generate hash functions
        self._generate_hash_functions()

    def _generate_hash_functions(self):
        """
        Generate m random hash functions using universal hashing.

        Universal hash function: h(x) = (a*x + b) mod p
        where:
        - p is a large prime
        - a is random in range (1, p-1)  # Note: a > 0
        - b is random in range (0, p-1)

        TODO: Generate m hash functions
        Each hash function is a tuple (a, b)
        """
        # TODO: Set random seed for reproducibility

        # TODO: Generate m hash functions
        # Hint: For each hash, generate random a (1 to p-1) and b (0 to p-1)
        # Hint: Store as list of tuples: [(a1, b1), (a2, b2), ...]

        raise NotImplementedError("Implement hash function generation")

    def _hash(self, x: int, hash_idx: int) -> int:
        """
        Apply the hash_idx-th hash function to value x.

        Args:
            x: Integer value to hash (shingle ID)
            hash_idx: Which hash function to use (0 to m-1)

        Returns:
            Hash value: (a*x + b) mod p
        """
        # TODO: Get the (a, b) parameters for this hash function
        # TODO: Compute (a*x + b) mod p

        raise NotImplementedError("Implement hash function")

    def compute_signature(self, shingle_set: Set[int]) -> np.ndarray:
        """
        Compute MinHash signature for a single document.

        For each hash function hᵢ:
        signature[i] = min(hᵢ(x) for x in shingle_set)

        Args:
            shingle_set: Set of shingle IDs for this document

        Returns:
            NumPy array of shape (num_hashes,) containing the signature
        """
        # TODO: Initialize signature array with infinity or max int
        # Hint: np.full(self.num_hashes, np.inf) or similar

        # TODO: For each hash function i:
        #   For each shingle x in the set:
        #     signature[i] = min(signature[i], hash_i(x))

        # Optimization hint: You can avoid nested loops by computing
        # all hash values for all shingles at once using vectorization

        raise NotImplementedError("Implement signature computation")

    def compute_signature_matrix(self,
                                 document_sets: List[Set[int]],
                                 show_progress: bool = True) -> np.ndarray:
        """
        Compute signature matrix for all documents.

        Args:
            document_sets: List of shingle ID sets
            show_progress: Whether to show progress bar

        Returns:
            Signature matrix of shape (num_hashes, num_documents)
        """
        from tqdm import tqdm

        n_docs = len(document_sets)
        # TODO: Initialize matrix of shape (m, n)
        # Hint: Use dtype=np.uint32 to save memory (assuming hashes fit in 32 bits)

        # TODO: Compute signature for each document
        # Hint: Use tqdm for progress tracking if show_progress=True

        raise NotImplementedError("Implement signature matrix computation")

    def estimate_jaccard_similarity(self,
                                    sig_a: np.ndarray,
                                    sig_b: np.ndarray) -> float:
        """
        Estimate Jaccard similarity between two documents using their signatures.

        Jaccard similarity ≈ (number of matching signature components) / m

        Args:
            sig_a: Signature vector for document A
            sig_b: Signature vector for document B

        Returns:
            Estimated Jaccard similarity (0 to 1)
        """
        # TODO: Count how many positions match
        # TODO: Return fraction of matches

        raise NotImplementedError("Implement similarity estimation")


def compute_true_jaccard_similarity(set_a: Set[int], set_b: Set[int]) -> float:
    """
    Compute the true Jaccard similarity between two sets.

    Jaccard(A, B) = |A ∩ B| / |A ∪ B|

    This is useful for verification and testing.

    Args:
        set_a: First set
        set_b: Second set

    Returns:
        Jaccard similarity (0 to 1)
    """
    # TODO: Compute intersection and union sizes
    # TODO: Handle edge case where both sets are empty

    raise NotImplementedError("Implement true Jaccard similarity")


# Testing and validation
if __name__ == "__main__":
    print("Testing MinHash implementation...")
    print("=" * 60)

    # Create sample document sets
    doc1 = {1, 2, 3, 4, 5}
    doc2 = {3, 4, 5, 6, 7}
    doc3 = {10, 11, 12, 13}

    # True Jaccard similarities:
    # doc1 vs doc2: {3,4,5} / {1,2,3,4,5,6,7} = 3/7 ≈ 0.43
    # doc1 vs doc3: {} / {1,2,3,4,5,10,11,12,13} = 0/9 = 0.0

    print("True Jaccard similarities:")
    # TODO: Uncomment when implemented
    # print(f"doc1 vs doc2: {compute_true_jaccard_similarity(doc1, doc2):.3f}")
    # print(f"doc1 vs doc3: {compute_true_jaccard_similarity(doc1, doc3):.3f}")

    print("\nTesting MinHash estimation...")
    # TODO: Uncomment when implemented
    # hasher = MinHasher(num_hashes=100)
    # sig1 = hasher.compute_signature(doc1)
    # sig2 = hasher.compute_signature(doc2)
    # sig3 = hasher.compute_signature(doc3)
    #
    # print(f"Estimated doc1 vs doc2: {hasher.estimate_jaccard_similarity(sig1, sig2):.3f}")
    # print(f"Estimated doc1 vs doc3: {hasher.estimate_jaccard_similarity(sig1, sig3):.3f}")
    #
    # print("\nWith more hash functions (better accuracy):")
    # hasher_large = MinHasher(num_hashes=1000)
    # sig1_l = hasher_large.compute_signature(doc1)
    # sig2_l = hasher_large.compute_signature(doc2)
    # print(f"Estimated doc1 vs doc2 (m=1000): {hasher_large.estimate_jaccard_similarity(sig1_l, sig2_l):.3f}")
