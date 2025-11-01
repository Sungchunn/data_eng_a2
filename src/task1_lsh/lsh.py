"""
Task I.3: Locality-Sensitive Hashing (LSH)

This module implements the LSH algorithm to find candidate similar pairs.

Key Concepts:
- Banding: Divide signature matrix into b bands of r rows each (m = b * r)
- Hash bands: Hash each band to buckets
- Candidate pairs: Documents that hash to same bucket in ANY band
- S-curve: Probability curve P(s) = 1 - (1 - s^r)^b

The beauty of LSH:
- Similar documents are likely to match in at least one band
- Dissimilar documents are unlikely to match in any band
- Avoids O(n²) pairwise comparisons!
"""

import numpy as np
from typing import List, Set, Tuple, Dict
from collections import defaultdict


class LSH:
    """
    Locality-Sensitive Hashing for finding similar document pairs.

    The algorithm:
    1. Divide m-row signature matrix into b bands of r rows each
    2. For each band:
       - Hash the r-dimensional vector to a bucket
       - Documents in same bucket are candidates
    3. Return all candidate pairs (union across all bands)
    """

    def __init__(self, num_bands: int = 20):
        """
        Initialize LSH.

        Args:
            num_bands: Number of bands (b)

        Note: The number of rows per band r = m / b
        where m is the number of hash functions in the signature matrix
        """
        self.num_bands = num_bands
        self.num_rows_per_band = None  # Will be set when processing signatures

    def _hash_band(self, band_vector: np.ndarray) -> int:
        """
        Hash a band vector to a bucket.

        A band vector is r signature values for a single document.
        We need to hash this r-dimensional vector to an integer bucket.

        Args:
            band_vector: NumPy array of shape (r,) containing signature values

        Returns:
            Integer hash/bucket value

        TODO: Implement band hashing
        Hint: Python's built-in hash() works but only on tuples, not arrays
        Hint: Convert to tuple first: hash(tuple(band_vector))
        """
        # TODO: Hash the band vector to an integer
        # Hint: Need to convert numpy array to hashable type (tuple)

        raise NotImplementedError("Implement band hashing")

    def find_candidate_pairs(self,
                            signature_matrix: np.ndarray,
                            show_progress: bool = True) -> Set[Tuple[int, int]]:
        """
        Find all candidate similar pairs using LSH.

        Args:
            signature_matrix: Shape (m, n) where m=hash functions, n=documents
            show_progress: Whether to show progress bar

        Returns:
            Set of tuples (i, j) where i < j, representing candidate pairs

        Algorithm:
        1. Verify m is divisible by b
        2. Compute r = m / b
        3. For each band:
           a. Extract r rows for this band
           b. For each document, hash its r-dimensional band vector
           c. Group documents by hash value
           d. All pairs in same bucket are candidates
        4. Union all candidate pairs across bands
        """
        from tqdm import tqdm

        m, n = signature_matrix.shape
        self.num_rows_per_band = m // self.num_bands

        # TODO: Verify that m is divisible by num_bands
        # If not, you can either raise error or use m // num_bands rows

        print(f"LSH Configuration:")
        print(f"  - Number of bands (b): {self.num_bands}")
        print(f"  - Rows per band (r): {self.num_rows_per_band}")
        print(f"  - Threshold estimate: s ≈ {(1/self.num_bands)**(1/self.num_rows_per_band):.3f}")
        print(f"  - Processing {n} documents...")

        # Set to store all candidate pairs
        candidate_pairs = set()

        # TODO: Iterate through each band
        # Hint: Use range(self.num_bands)

        iterator = tqdm(range(self.num_bands)) if show_progress else range(self.num_bands)

        for band_idx in iterator:
            # TODO: Extract rows for this band
            # Band i uses rows [i*r : (i+1)*r]
            # Shape will be (r, n)

            # TODO: Hash each document's band vector to a bucket
            # Create a dictionary: bucket_hash -> list of document IDs

            # TODO: For each bucket with multiple documents,
            # add all pairs to candidate_pairs
            # Remember: Only add (i, j) where i < j to avoid duplicates

            pass

        raise NotImplementedError("Implement candidate pair finding")

    def find_candidate_pairs_optimized(self,
                                      signature_matrix: np.ndarray) -> Set[Tuple[int, int]]:
        """
        Optimized version using parallel processing (optional enhancement).

        You can implement this later if needed for performance.
        """
        # TODO (Optional): Implement parallel version
        # Hint: Use multiprocessing or joblib
        pass


def compute_s_curve_probability(similarity: float,
                                num_bands: int,
                                rows_per_band: int) -> float:
    """
    Compute the probability that a pair with given Jaccard similarity
    becomes a candidate pair.

    Formula: P(candidate | similarity=s) = 1 - (1 - s^r)^b

    where:
    - s = Jaccard similarity
    - r = rows per band
    - b = number of bands

    Args:
        similarity: Jaccard similarity (0 to 1)
        num_bands: Number of bands (b)
        rows_per_band: Rows per band (r)

    Returns:
        Probability of becoming a candidate (0 to 1)
    """
    # TODO: Implement S-curve formula
    # Hint: Be careful with edge cases (s=0 or s=1)

    raise NotImplementedError("Implement S-curve probability")


def analyze_lsh_parameters(num_bands_list: List[int],
                          num_hashes: int = 100) -> None:
    """
    Analyze different LSH parameter configurations.

    This helps you understand the tradeoff between:
    - False positives: Dissimilar pairs marked as candidates
    - False negatives: Similar pairs missed

    Args:
        num_bands_list: List of different b values to try
        num_hashes: Total number of hash functions (m)
    """
    import matplotlib.pyplot as plt

    # Create S-curve plots
    similarities = np.linspace(0, 1, 100)

    plt.figure(figsize=(12, 6))

    for num_bands in num_bands_list:
        if num_hashes % num_bands != 0:
            continue

        rows_per_band = num_hashes // num_bands
        probabilities = [
            compute_s_curve_probability(s, num_bands, rows_per_band)
            for s in similarities
        ]

        threshold = (1 / num_bands) ** (1 / rows_per_band)

        plt.plot(similarities, probabilities,
                label=f'b={num_bands}, r={rows_per_band}, threshold≈{threshold:.2f}')

    plt.xlabel('Jaccard Similarity')
    plt.ylabel('Probability of becoming candidate')
    plt.title('LSH S-Curves for Different Parameters')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('lsh_s_curves.png', dpi=150, bbox_inches='tight')
    plt.close()

    print("S-curve analysis saved to lsh_s_curves.png")


# Testing
if __name__ == "__main__":
    print("Testing LSH implementation...")
    print("=" * 60)

    # Create a small test signature matrix
    # Shape: (100 hash functions, 5 documents)
    np.random.seed(42)
    test_signatures = np.random.randint(0, 1000, size=(100, 5), dtype=np.uint32)

    # Make doc 0 and doc 1 similar (copy some rows)
    test_signatures[:50, 1] = test_signatures[:50, 0]

    print("Test signature matrix:", test_signatures.shape)

    # TODO: Uncomment when implemented
    # lsh = LSH(num_bands=20)
    # candidates = lsh.find_candidate_pairs(test_signatures)
    #
    # print(f"\nFound {len(candidates)} candidate pairs:")
    # for i, j in sorted(candidates):
    #     print(f"  ({i}, {j})")

    # Test S-curve
    print("\nTesting S-curve computation...")
    # TODO: Uncomment when implemented
    # s = 0.5
    # b = 20
    # r = 5
    # prob = compute_s_curve_probability(s, b, r)
    # print(f"P(candidate | s={s}, b={b}, r={r}) = {prob:.3f}")
