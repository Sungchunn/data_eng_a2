# Data Engineering Assignment 2: LSH and Frequent Pattern Mining

## Project Overview

This project implements two fundamental data mining algorithms:
1. **Task I**: Locality-Sensitive Hashing (LSH) for finding similar documents
2. **Task II**: Park-Chen-Yu (PCY) algorithm for frequent itemset mining

## Project Structure

```
data_eng_a2/
├── Data/                          # Datasets (not committed to Git)
│   ├── emails.csv                 # Enron email dataset (Task I)
│   └── Groceries_dataset.csv      # Groceries dataset (Task II)
│
├── src/                           # Source code
│   ├── task1_lsh/                 # Task I: LSH Implementation
│   │   ├── preprocessing.py       # Text cleaning and shingling
│   │   ├── minhash.py            # MinHash signature generation
│   │   ├── lsh.py                # LSH algorithm
│   │   └── pipeline.py           # Full LSH pipeline
│   │
│   └── task2_pcy/                 # Task II: PCY Implementation
│       ├── pcy.py                # PCY algorithm
│       ├── association_rules.py  # Association rule generation
│       └── pipeline.py           # Full PCY pipeline
│
├── experiments/                   # Experiments and analysis scripts
│   ├── lsh_experiments.py        # Task I parameter tuning
│   └── pcy_experiments.py        # Task II analysis
│
├── notebooks/                     # Jupyter notebooks for exploration
│
├── tests/                         # Unit tests
│
├── pyproject.toml                # Poetry dependencies
└── README.md                     # This file
```

## Architecture Overview

### Task I: LSH Pipeline (Finding Similar Documents)

The LSH pipeline consists of four main components that work sequentially:

```
Raw Email Text
    ↓
[1. Preprocessing & Shingling]
    ↓
Set of k-shingles (+ compression dictionary)
    ↓
[2. MinHashing]
    ↓
Signature Matrix (m × n)
    ↓
[3. LSH Banding]
    ↓
Candidate Pairs (similar documents)
    ↓
[4. Verification & Analysis]
```

**Component Details:**

1. **Preprocessing & Shingling** (`src/task1_lsh/preprocessing.py`)
   - Cleans email text (lowercase, remove punctuation, etc.)
   - Creates k-shingles (character or word-based)
   - Builds compression dictionary mapping shingles → integers
   - **Key Decision**: Choice of k affects granularity

2. **MinHashing** (`src/task1_lsh/minhash.py`)
   - Generates m hash functions using universal hashing
   - Creates signature matrix (m rows × n documents)
   - Uses h(x) = (a*x + b) mod p for efficiency
   - **Key Decision**: More hash functions (m) = better accuracy but slower

3. **LSH Algorithm** (`src/task1_lsh/lsh.py`)
   - Divides signature matrix into b bands of r rows each
   - Hashes each band to buckets
   - Documents in same bucket → candidate pairs
   - **Key Decision**: b and r control precision/recall tradeoff

4. **Pipeline Orchestration** (`src/task1_lsh/pipeline.py`)
   - Coordinates all components
   - Handles parallelization for performance
   - Manages sampling for experiments

### Task II: PCY Pipeline (Frequent Itemsets)

The PCY algorithm makes multiple passes over transactional data:

```
Transaction Database
    ↓
[Pass 1: Frequent Items + Hash Table]
    ↓
L₁ (frequent 1-itemsets) + Bitmap
    ↓
[Pass 2: Frequent Pairs]
    ↓
L₂ (frequent 2-itemsets)
    ↓
[Pass 3+: Larger Itemsets]
    ↓
All Frequent Itemsets
    ↓
[Association Rule Generation]
    ↓
High-Confidence Rules
```

**Component Details:**

1. **PCY Algorithm** (`src/task2_pcy/pcy.py`)
   - Pass 1: Count items, hash pairs into table
   - Pass 2: Use bitmap to filter candidate pairs
   - Pass k: Generate k-itemsets from (k-1)-itemsets
   - **Key Decision**: Hash table size vs memory tradeoff

2. **Association Rules** (`src/task2_pcy/association_rules.py`)
   - Generates rules L → R from frequent itemsets
   - Filters by confidence threshold
   - Returns top-k rules by confidence
   - **Key Decision**: Efficient generation without brute force

## Tools and Dependencies

### Core Libraries

- **NumPy**: Matrix operations for signature matrix, efficient array operations
- **Pandas**: Reading CSV datasets, data manipulation
- **tqdm**: Progress bars for long-running operations

### Tool Interactions

```
[Data Loading]
     ↓
  Pandas → CSV parsing, DataFrame operations
     ↓
[Computation]
     ↓
  NumPy → Signature matrices, hash computations
     ↓
[Monitoring]
     ↓
  tqdm → Progress tracking during passes
```

## Key Algorithms Explained

### LSH S-Curve

The probability that two documents with Jaccard similarity s become a candidate pair:

```
P(candidate) = 1 - (1 - s^r)^b
```

Where:
- b = number of bands
- r = rows per band (m/b)
- s = Jaccard similarity

This creates an S-shaped curve that determines the similarity threshold.

### Universal Hashing (MinHash)

```python
h(x) = (a * x + b) mod p
```

Where:
- p = large prime number
- a, b = random coefficients (0 < a < p, 0 ≤ b < p)
- Each hash function has different random a, b

### PCY Hash Function

For pairs (i, j):
```python
bucket = hash(i, j) mod table_size
```

Frequent buckets indicate potentially frequent pairs.

## Getting Started

### Installation

```bash
# Install dependencies
poetry install

# Activate virtual environment
poetry shell
```

### Running Experiments

```bash
# Task I: LSH parameter tuning
python experiments/lsh_experiments.py

# Task II: PCY analysis
python experiments/pcy_experiments.py
```

### Running Full Pipeline

```bash
# Task I: Find similar emails
python src/task1_lsh/pipeline.py

# Task II: Mine frequent itemsets
python src/task2_pcy/pipeline.py
```

## Performance Considerations

### Task I Optimizations

1. **Parallelization**: MinHash computation can be parallelized per document
2. **Sampling**: Use smaller samples during development
3. **Memory**: Store signature matrix efficiently (uint32 instead of float64)

### Task II Optimizations

1. **Bitmap**: Compress hash table to 1-bit per bucket after Pass 1
2. **Early Termination**: Stop when Lₖ becomes empty
3. **Efficient Counting**: Use dictionaries for sparse itemset counting

## Parameter Guidelines

### Task I (LSH)

- **k (shingle size)**:
  - k=2-3 for character shingles
  - k=1-2 for word shingles

- **m (hash functions)**:
  - Start with 100-200
  - More = better accuracy, slower

- **b (bands)**:
  - Controls threshold: s ≈ (1/b)^(1/r)
  - Typical: 20-50 bands

### Task II (PCY)

- **Support threshold s**:
  - Start with 0.01-0.05 (1-5%)
  - Higher = fewer itemsets

- **Hash table size**:
  - Larger = better filtering
  - Typical: 10⁶ - 10⁷ entries

- **Confidence threshold c**:
  - 0.5-0.8 for strong rules
  - Higher = stricter rules

## Next Steps

1. Implement preprocessing and shingling module
2. Implement MinHash signature generation
3. Implement LSH algorithm
4. Run experiments and tune parameters
5. Implement PCY algorithm
6. Implement association rule generation
7. Document findings and prepare demo
