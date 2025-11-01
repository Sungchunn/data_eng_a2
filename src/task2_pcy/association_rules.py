"""
Task II.2: Association Rules Generation

This module generates association rules from frequent itemsets.

Key Concepts:
- Association Rule: L → R (if L, then R)
  where L and R are disjoint itemsets
- Confidence: P(R | L) = support(L ∪ R) / support(L)
- High confidence rule: Confidence ≥ threshold

Example:
If {milk, bread} → {butter} has confidence 0.8,
it means 80% of transactions with milk and bread also have butter.

Algorithm:
For each frequent itemset I:
  For each non-empty subset L of I:
    R = I - L
    if confidence(L → R) ≥ threshold:
      output rule L → R
"""

from typing import List, Dict, Set, FrozenSet, Tuple
from collections import defaultdict


class AssociationRuleGenerator:
    """
    Generates association rules from frequent itemsets.
    """

    def __init__(self, min_confidence: float = 0.5):
        """
        Initialize the rule generator.

        Args:
            min_confidence: Minimum confidence threshold (0 to 1)
        """
        self.min_confidence = min_confidence
        self.rules = []  # List of (left, right, confidence, support) tuples

    def _compute_confidence(self,
                           left: FrozenSet[str],
                           right: FrozenSet[str],
                           itemset_support: Dict[FrozenSet, int],
                           total_transactions: int) -> float:
        """
        Compute confidence for rule left → right.

        Confidence(L → R) = support(L ∪ R) / support(L)

        Args:
            left: Left-hand side itemset
            right: Right-hand side itemset
            itemset_support: Dictionary mapping itemset → count
            total_transactions: Total number of transactions

        Returns:
            Confidence value (0 to 1)

        TODO: Implement confidence computation
        """
        # TODO: Get support for L ∪ R (the full itemset)
        # TODO: Get support for L (left side only)
        # TODO: Compute confidence = support(L ∪ R) / support(L)

        # Edge case: Handle division by zero

        raise NotImplementedError("Implement confidence computation")

    def _generate_subsets(self, itemset: FrozenSet[str]) -> List[FrozenSet[str]]:
        """
        Generate all non-empty proper subsets of an itemset.

        A proper subset excludes the empty set and the full set.

        Example:
        {A, B, C} → [{A}, {B}, {C}, {A,B}, {A,C}, {B,C}]

        Args:
            itemset: The itemset

        Returns:
            List of all non-empty proper subsets

        TODO: Implement subset generation
        Hint: Use itertools.combinations
        """
        from itertools import combinations

        # TODO: Generate all subsets of size 1 to len(itemset)-1
        # Hint: combinations(itemset, r) gives all r-element subsets

        raise NotImplementedError("Implement subset generation")

    def generate_rules(self,
                      frequent_itemsets: Dict[int, Dict[FrozenSet, int]],
                      total_transactions: int) -> List[Tuple[FrozenSet, FrozenSet, float, float]]:
        """
        Generate all association rules from frequent itemsets.

        For each frequent itemset of size ≥ 2:
          For each non-empty proper subset L:
            R = itemset - L
            Compute confidence
            If confidence ≥ threshold, add rule

        Args:
            frequent_itemsets: Dict mapping size → {itemset: count}
            total_transactions: Total number of transactions

        Returns:
            List of rules as tuples (left, right, confidence, support)
            where support is the support of the full itemset (left ∪ right)

        TODO: Implement rule generation
        """
        from tqdm import tqdm

        self.rules = []

        # Combine all frequent itemsets into one dict for lookup
        all_itemsets = {}
        for k_itemsets in frequent_itemsets.values():
            all_itemsets.update(k_itemsets)

        # TODO: For each frequent itemset of size >= 2:
        #   - Generate all non-empty proper subsets
        #   - For each subset L:
        #       R = itemset - L
        #       Compute confidence
        #       If confidence >= min_confidence:
        #           Add rule (L, R, confidence, support)

        raise NotImplementedError("Implement rule generation")

    def get_top_rules(self, k: int = 10) -> List[Tuple[FrozenSet, FrozenSet, float, float]]:
        """
        Get top k rules by confidence.

        Args:
            k: Number of rules to return

        Returns:
            List of top k rules sorted by confidence (descending)
        """
        # TODO: Sort rules by confidence (descending)
        # TODO: Return top k

        raise NotImplementedError("Implement top rules selection")

    def print_rules(self, rules: List[Tuple[FrozenSet, FrozenSet, float, float]] = None):
        """
        Print rules in a readable format.

        Args:
            rules: List of rules to print (if None, print all rules)
        """
        if rules is None:
            rules = self.rules

        print("\n" + "=" * 80)
        print("Association Rules:")
        print("=" * 80)

        for i, (left, right, confidence, support) in enumerate(rules, 1):
            left_str = "{" + ", ".join(sorted(left)) + "}"
            right_str = "{" + ", ".join(sorted(right)) + "}"
            print(f"{i}. {left_str} → {right_str}")
            print(f"   Confidence: {confidence:.3f}, Support: {support:.3f}")

        print("=" * 80)


def generate_and_analyze_rules(frequent_itemsets: Dict[int, Dict[FrozenSet, int]],
                               total_transactions: int,
                               min_confidence: float = 0.5,
                               top_k: int = 10) -> None:
    """
    Generate and analyze association rules.

    Args:
        frequent_itemsets: Frequent itemsets from PCY
        total_transactions: Total number of transactions
        min_confidence: Minimum confidence threshold
        top_k: Number of top rules to display
    """
    print(f"\nGenerating association rules with min_confidence={min_confidence}...")

    generator = AssociationRuleGenerator(min_confidence=min_confidence)
    rules = generator.generate_rules(frequent_itemsets, total_transactions)

    print(f"Generated {len(rules)} rules")

    if len(rules) > 0:
        top_rules = generator.get_top_rules(k=top_k)
        print(f"\nTop {min(top_k, len(top_rules))} rules by confidence:")
        generator.print_rules(top_rules)


# Testing
if __name__ == "__main__":
    print("Testing Association Rule Generation...")
    print("=" * 60)

    # Sample frequent itemsets
    # In practice, these come from PCY algorithm
    sample_itemsets = {
        1: {
            frozenset(['milk']): 50,
            frozenset(['bread']): 60,
            frozenset(['butter']): 40,
        },
        2: {
            frozenset(['milk', 'bread']): 40,
            frozenset(['milk', 'butter']): 30,
            frozenset(['bread', 'butter']): 35,
        },
        3: {
            frozenset(['milk', 'bread', 'butter']): 25,
        }
    }

    total_trans = 100

    print("Sample frequent itemsets:")
    for k, itemsets in sample_itemsets.items():
        print(f"  Size {k}:")
        for itemset, count in itemsets.items():
            support = count / total_trans
            print(f"    {set(itemset)}: support={support:.2f}")

    # Example confidence calculation:
    # {milk} → {bread}:
    #   confidence = support({milk, bread}) / support({milk})
    #             = 40 / 50 = 0.8

    # TODO: Uncomment when implemented
    # generator = AssociationRuleGenerator(min_confidence=0.6)
    # rules = generator.generate_rules(sample_itemsets, total_trans)
    # print(f"\nGenerated {len(rules)} rules with confidence >= 0.6")
    # generator.print_rules()
    #
    # print("\nTop 5 rules:")
    # top_rules = generator.get_top_rules(k=5)
    # generator.print_rules(top_rules)
