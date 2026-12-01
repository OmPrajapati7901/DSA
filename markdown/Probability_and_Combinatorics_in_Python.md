###### ALGORITHMS / MATHEMATICAL TECHNIQUES

# Probability & Combinatorics in Python

### A comprehensive, structured, pattern-based guide

Learn to count outcomes, calculate probabilities, and replace exhaustive search with efficient mathematical reasoning. Designed for data structures and algorithms, competitive programming, and coding interview preparation.

|**Guide at a glance**|**Contents**|
|---|---|
|Foundations • pp. 2–5|Recognition, decision tree, formulas, Python tools|
|17 core patterns • pp. 6–29|Counting rules, permutations, combinations, DP, modular arithmetic, probability<br>and sampling|
|Advanced applications • pp.<br>30–31|Derangements, Monte Carlo, other DSA techniques|
|Revision toolkit • pp. 32–44|Problem-solving framework, pitfalls, templates, complexity, practice roadmap,<br>exercises and cheat sheet|

PRINT EDITION • Interactive explorers are reproduced as static examples at their original default settings; the practice tracker and quiz are converted into printable study tools.

###### FOUNDATIONS

## 1. Core intuition

Combinatorics asks **how many ways** something can happen. Probability asks **how likely** something is to happen. Unlike Two Pointers, Sliding Window or Prefix Sum, these techniques use mathematical shortcuts to count arrangements, selections, distributions, random events, paths and expected values.

![Figure 1](images/Probability_and_Combinatorics_in_Python/figure-01.png)

**Figure 1.** Choosing two distinct elements from A, B, C, D: six unordered combinations and twelve ordered permutations.

For a uniformly random unordered selection of two distinct elements, the probability of choosing A and B is 1/6. The goal is to count possibilities rather than generate all of them.

#### 2. When should you use this technique?

|**Problem keyword**|**Likely technique**|
|---|---|
|Number of ways|Combinatorics or counting DP|
|Arrange, reorder, rank|Permutations|
|Choose, select, committee|Combinations|
|Number of subsets|Powers of 2|
|Distribute identical objects|Stars and Bars|
|At least one|Complement counting|
|Exactly K successes|Binomial probability|
|Randomly selected|Probability|
|Average number of operations|Expected value|
|Overlapping conditions|Inclusion-Exclusion|
|Count paths|Combinatorics or DP|
|Number of valid sequences|Catalan numbers or DP|
|Return answer modulo 10⁹ + 7|Modular arithmetic|

## Pattern recognition & classification

![Figure 2](images/Probability_and_Combinatorics_in_Python/figure-02.png)

**Figure 2.** Decision tree for selecting a counting or probability technique from the problem structure.

###### FOUNDATIONS / PATTERN INDEX

## 3. Master pattern classification

|**#**|**Pattern**|**Importance**|
|---|---|---|
|1|Addition and Multiplication Rule|Very high|
|2|Factorials and Permutations|Very high|
|3|Combinations (nCr)|Very high|
|4|Subset Counting|Very high|
|5|Frequency-Based Counting|Very high|
|6|Stars and Bars|Medium|
|7|Grid Path Counting|High|
|8|Catalan Numbers|High|
|9|Inclusion-Exclusion Principle|High|
|10|Counting with Dynamic Programming|Very high|
|11|Modular Combinatorics|High|
|12|Basic and Conditional Probability|Very high|
|13|Complement Probability|High|
|14|Binomial and Hypergeometric Probability|High|
|15|Expected Value|High|
|16|Probability Dynamic Programming|High|
|17|Randomized Sampling|Medium|

###### FOUNDATIONS

## 4. Essential mathematical foundations

|**Concept**|**Formula**|
|---|---|
|Factorial|n! = n(n−1)···1|
|Permutation|P(n,r) = n! / (n−r)!|
|Combination|C(n,r) = n! / [r!(n−r)!]|
|Number of subsets|2ⁿ|
|Unordered pairs|n(n−1)/2|
|Basic probability|Favorable outcomes / Total outcomes|
|Complement|P(Aᶜ) = 1 − P(A)|
|Expected value|E[X] = Σ xP(X=x)|

The basic favorable/total probability formula assumes that all elementary outcomes are equally likely. The notation C(n,r) and P(n,r) is used throughout for binomial coefficients and permutations.

#### Python built-in tools

```python
from math import factorial, comb, perm, prod
from itertools import permutations, combinations, product
from collections import Counter
from fractions import Fraction
```

```python
print(factorial(5))  # 120
print(perm(5, 2))    # 20
print(comb(5, 2))    # 10
print(prod([2, 3, 4]))  # 24
```

**Important distinction:** math.comb() and math.perm() calculate the number of possibilities. itertools.combinations() and itertools.permutations() generate the possibilities. Avoid generating all possibilities when only the count is required.

###### 5. COMBINATORICS PATTERNS

## Pattern 1. Addition and Multiplication Rule

**Recognition:** multiple choices, stages or mutually exclusive cases.

#### Addition rule — OR

If task A can be performed in m ways OR task B in n ways, and the cases do not overlap, the total is m + n.

#### Multiplication rule — AND

If each of m choices for task A can be combined with each of n choices for task B, the total is m × n.

![Figure 3](images/Probability_and_Combinatorics_in_Python/figure-03.png)

**Figure 3.** Three shirt choices and two trouser choices produce six distinct outfits.

#### General Python template

```python
from math import prod
def count_ways(choices):
    return prod(choices)
print(count_ways([3, 2]))     # 6
print(count_ways([3, 2, 4]))  # 24
```

#### Example: PIN codes

A four-digit PIN allows repeated digits and leading zeros.

```python
def count_pins(length):
    return 10 ** length
print(count_pins(4))  # 10000
```

**Complexity:** O(k) arithmetic operations for k choice stages using the general template.

**Practice:** Letter Combinations of a Phone Number, Count Good Numbers, password counting, Cartesian products.

###### COMBINATORICS

## Pattern 2. Factorials and Permutations

**Recognition:** order matters, distinct positions or rankings; objects cannot be reused unless explicitly allowed.

#### A. Arrange all distinct elements

n!

```python
from math import factorial
def count_arrangements(n):
    return factorial(n)
print(count_arrangements(4))  # 24
```

#### B. Arrange r elements from n distinct elements

P(n,r) = n! / (n−r)!

Example: select a president, vice president and secretary from five people.

```python
from math import perm
print(perm(5, 3))  # 60
```

#### C. Permutations with duplicate elements

![Figure 4](images/Probability_and_Combinatorics_in_Python/figure-04.png)

**Figure 4.** The string AAB has three unique arrangements; the two A characters are indistinguishable.

```python
from collections import Counter
from math import factorial, prod
def unique_permutations(s):
    freq = Counter(s)
    denominator = prod(
        factorial(count) for count in freq.values()
    )
    return factorial(len(s)) // denominator
print(unique_permutations("AAB"))     # 3
print(unique_permutations("BANANA"))  # 60
```

###### COMBINATORICS / CONTINUED

## Permutations and combinations

#### D. Generate actual permutations

```python
from itertools import permutations
def generate_permutations(nums):
    return list(permutations(nums))
print(generate_permutations([1, 2, 3]))
# [(1, 2, 3), (1, 3, 2), (2, 1, 3),
# (2, 3, 1), (3, 1, 2), (3, 2, 1)]
```

**Complexity:** Generating all full permutations requires O(n × n!) time and output space.

**Practice:** LC 46 — Permutations; LC 47 — Permutations II; LC 60 — Permutation Sequence; LC 2514 — Count Anagrams.

#### Pattern 3. Combinations (nCr)

**Recognition:** choose r elements from n, where order does not matter: groups, teams, pairs or fixed-size subsets.

##### C(n,r) = n! / [r!(n−r)!]

```python
from math import comb
def count_selections(n, r):
    return comb(n, r)
print(count_selections(5, 3))  # 10
```

![Figure 5](images/Probability_and_Combinatorics_in_Python/figure-05.png)

**Figure 5.** Permutation versus combination explorer at n = 5 and r = 3. Permutations = combinations × r! (10 × 6 = 60).

#### Important identities

![](images/Probability_and_Combinatorics_in_Python/extra-p008-13.png)

The last identity is Pascal’s identity, useful in dynamic programming.

###### COMBINATORICS / CONTINUED

## Combinations and subset counting

#### Manual combination implementation

```python
def nCr(n, r):
    if r < 0 or r > n:
        return 0
    r = min(r, n - r)
    result = 1
    for i in range(1, r + 1):
        result = result * (n - i + 1) // i
    return result
```

**Complexity:** O(min(r,n−r)) arithmetic operations, O(1) auxiliary variables excluding large integers.

**Practice:** LC 77 — Combinations; LC 118 — Pascal’s Triangle; LC 62 — Unique Paths.

#### Pattern 4. Subset Counting

**Recognition:** each element independently has two choices: include or exclude. For n distinct elements or distinguishable positions, the total is 2ⁿ.

![Figure 6](images/Probability_and_Combinatorics_in_Python/figure-06.png)

**Figure 6.** The eight subsets of [1, 2, 3], including the empty subset.

```python
def count_subsets(nums):
    return 2 ** len(nums)
```

|**Requirement**|**Formula**|
|---|---|
|All subsets|2ⁿ|
|Nonempty subsets|2ⁿ − 1|
|Subsets of size k|C(n,k)|
|Proper subsets|2ⁿ − 1|
|Even-sized subsets, n ≥ 1|2ⁿ⁻¹|
|Odd-sized subsets, n ≥ 1|2ⁿ⁻¹|

###### COMBINATORICS / CONTINUED

## Subset duplicates and frequency counting

#### Subsets with duplicate elements

For [1, 2, 2], element 1 can appear 0 or 1 times; element 2 can appear 0, 1 or 2 times. The number of unique multiset subsets is 2 × 3 = 6. In general, multiply (fᵢ + 1) over all distinct values.

```python
from collections import Counter
from math import prod
def count_unique_subsets(nums):
    freq = Counter(nums)
    return prod(count + 1 for count in freq.values())
print(count_unique_subsets([1, 2, 2]))  # 6
```

**Practice:** LC 78 — Subsets; LC 90 — Subsets II; LC 1863 — Sum of All Subset XOR Totals.

#### Pattern 5. Frequency-Based Combinatorial Counting

Combine hashing and combinatorics when counting identical pairs, triplets, or index groups sharing a property. Nested loops can often be replaced by frequency counts.

###### Example: LC 1512 — Number of Good Pairs

Given nums = [1, 2, 3, 1, 1, 3], count pairs (i, j) with nums[i] == nums[j] and i < j.

```python
def numIdenticalPairs(nums):
    count = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                count += 1
    return count
```

Brute force takes O(n²). If a number occurs f times, the number of identical pairs is C(f,2) = f(f−1)/2.

![Figure 7](images/Probability_and_Combinatorics_in_Python/figure-07.png)

**Figure 7.** Three occurrences of 1 produce three edges; two occurrences of 3 produce one edge. Total good pairs = 4.

## Frequency counting: optimized solutions

```python
from collections import Counter
def numIdenticalPairs(nums):
    freq = Counter(nums)
    return sum(f * (f - 1) // 2 for f in freq.values())
```

#### Online counting approach

```python
from collections import defaultdict
def numIdenticalPairs(nums):
    freq = defaultdict(int)
    ans = 0
    for num in nums:
        ans += freq[num]
        freq[num] += 1
    return ans
```

#### Dry run

|**Current number**|**Previous frequency**|**New pairs**|**Total**|
|---|---|---|---|
|1|0|0|0|
|2|0|0|0|
|3|0|0|0|
|1|1|1|1|
|1|2|2|3|
|3|1|1|4|

**Complexity:** O(n) expected time and O(k) space for k distinct elements.

#### Generalization

|**Count**|**Formula**|
|---|---|
|Identical pairs|C(f,2)|
|Identical triplets|C(f,3)|
|Identical groups of size k|C(f,k)|
|Pairs between two distinct groups|f₁f₂|

**Practice:** LC 1512 — Number of Good Pairs; LC 1010 — Pairs of Songs With Total Durations Divisible by 60; LC 2364 — Count Number of Bad Pairs; LC 923 — 3Sum With Multiplicity.

###### COMBINATORICS

## Pattern 6. Stars and Bars

**Recognition:** distribute identical objects among distinct groups, count nonnegative integer solutions, or select with repetition.

#### A. Empty groups allowed

![](images/Probability_and_Combinatorics_in_Python/extra-p012-04.png)

Example: distribute five identical chocolates among three children.

![Figure 8](images/Probability_and_Combinatorics_in_Python/figure-08.png)

**Figure 8.** Three possible allocations, with stars for chocolates and bars as separators. Choose two of seven positions: C(7,2) = 21.

```python
from math import comb
def distribute_objects(n, k):
    return comb(n + k - 1, k - 1)
print(distribute_objects(5, 3))  # 21
```

#### B. Every group receives at least one object

Give one object to each group first; distribute the remaining n−k objects. For xᵢ ≥ 1, the number of allocations is C(n−1,k−1).

```python
from math import comb
def distribute_positive(n, k):
    if n < k:
        return 0
    return comb(n - 1, k - 1)
print(distribute_positive(5, 3))  # 6
```

#### C. Select with repetition

Choose r objects from n distinct types, with unlimited repetition and no order: C(n+r−1,r). If groups also have maximum capacities, use Inclusion-Exclusion or DP instead.

**Practice:** LC 1641 — Count Sorted Vowel Strings; LC 2928 and 2929 — Distribute Candies Among Children I and II.

###### COMBINATORICS

## Pattern 7. Grid Path Counting

**Recognition:** count grid paths with only right/down moves and no obstacles or additional constraints.

**Example: LC 62 — Unique Paths**

![Figure 9](images/Probability_and_Combinatorics_in_Python/figure-09.png)

**Figure 9.** A 3 × 4 grid. Every valid path uses three right moves and two down moves; the illustrated path is one of ten.

An m × n grid requires m−1 down moves and n−1 right moves, or m+n−2 total moves.

Unique paths = C(m+n−2, m−1)

```python
from math import comb
def uniquePaths(m, n):
    return comb(m + n - 2, m - 1)
print(uniquePaths(3, 4))  # 10
```

#### Dynamic programming alternative

```python
def uniquePaths(m, n):
    dp = [1] * n
    for i in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j - 1]
    return dp[-1]
```

|**Approach**|**Time**|**Auxiliary space**|
|---|---|---|
|Uncached recursion|Exponential upper bound|O(m+n)|
|2D DP|O(mn)|O(mn)|
|1D DP|O(mn)|O(n)|
|Iterative combination|O(min(m,n)) arithmetic ops|O(1) variables|

Prefer the formula for unrestricted paths; DP is more flexible for obstacles or extra constraints.

**Practice:** LC 62 — Unique Paths; LC 63 — Unique Paths II; LC 2400 — Number of Ways to Reach a Position After Exactly k Steps.

###### COMBINATORICS

## Pattern 8. Catalan Numbers

**Recognition:** valid parentheses, balanced sequences, unique binary search trees, noncrossing connections, and paths that cannot cross a diagonal.

##### Cₙ = C(2n,n) / (n+1)

|**n**|**0**|**1**|**2**|**3**|**4**|**5**|**6**|**7**|
|---|---|---|---|---|---|---|---|---|
|Catalan|1|1|2|5|14|42|132|429|

![Figure 10](images/Probability_and_Combinatorics_in_Python/figure-10.png)

**Figure 10.** The five valid arrangements of three pairs of parentheses. Each prefix has at least as many opening as closing parentheses.

C(2n,n) counts all arrangements, including invalid sequences such as )))(((. Catalan numbers exclude those invalid arrangements.

```python
from math import comb
def catalan(n):
    return comb(2 * n, n) // (n + 1)
print(catalan(3))  # 5
print(catalan(5))  # 42
```

#### Dynamic programming recurrence

Cₙ = Σ Cᵢ Cₙ₋₁₋ᵢ   (i = 0 to n−1),   C₀ = 1

```python
def catalan_dp(n):
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        for j in range(i):
            dp[i] += dp[j] * dp[i - 1 - j]
    return dp[n]
```

**Complexity:** O(n²) time and O(n) space for DP.

**Practice:** LC 22 — Generate Parentheses (generation); LC 96 — Unique Binary Search Trees; LC 95 — Unique Binary Search Trees II; LC 1259 — Handshakes That Don’t Cross.

## Pattern 9. Inclusion-Exclusion Principle

**Recognition:** overlapping conditions, outcomes counted multiple times, or multiples of several numbers.

![Figure 11](images/Probability_and_Combinatorics_in_Python/figure-11.png)

**Figure 11.** Numbers 1–100 divisible by 3 or 5: 33 multiples of 3, 20 multiples of 5, 6 common multiples. The union contains 47.

```python
from math import lcm
def count_divisible(n, a, b):
    return n // a + n // b - n // lcm(a, b)
print(count_divisible(100, 3, 5))  # 47
```

#### Three sets

|A ∪ B ∪ C| = |A| + |B| + |C| − |A ∩ B| − |A ∩ C| − |B ∩ C| + |A ∩ B ∩ C|

#### General template for multiple positive divisors

```python
from itertools import combinations
from math import lcm
def count_divisible(n, divisors):
    ans = 0
    k = len(divisors)
    for size in range(1, k + 1):
        for group in combinations(divisors, size):
            count = n // lcm(*group)
            if size % 2 == 1:
                ans += count
            else:
                ans -= count
    return ans
```

Add odd-sized intersections and subtract even-sized ones. Useful for relatively few conditions.

**Complexity:** O(k × 2ᵏ) arithmetic-operation upper bound; O(k) auxiliary space.

**Practice:** LC 1201 — Ugly Number III; LC 2929 — Distribute Candies Among Children II; LC 3116 — Kth Smallest Amount With Single Denomination Combination.

###### COMBINATORICS

## Pattern 10. Counting with Dynamic Programming

**Recognition:** no simple formula, earlier decisions affect later choices, forbidden arrangements, or number of ways to reach a state.

dp[state] = sum of dp[previous valid states]

#### Example: LC 70 — Climbing Stairs

You can climb one or two stairs at a time. The final move comes from stair n−1 or n−2, so dp[i] = dp[i−1] + dp[i−2].

```python
def climbStairs(n):
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        dp[i] = dp[i - 1]
        if i >= 2:
            dp[i] += dp[i - 2]
    return dp[n]
```

![Figure 12](images/Probability_and_Combinatorics_in_Python/figure-12.png)

**Figure 12.** Climbing stairs dry run for n = 0 through 5. Each state after the first two sums the previous two.

#### Example: LC 518 — Coin Change II

Count combinations making a target amount with unlimited reuse of each distinct positive coin denomination.

```python
def change(amount, coins):
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in coins:
        for total in range(coin, amount + 1):
            dp[total] += dp[total - coin]
    return dp[amount]
print(change(4, [1, 2]))  # 3
```

Valid combinations: (1,1,1,1), (1,1,2), (2,2).

###### COMBINATORICS / CONTINUED

## Counting DP: loop order

#### Critical difference: combinations versus permutations

Changing the loop order changes the meaning of the result. For coins [1,2] and target 4, the permutations approach additionally counts (1,2,1) and (2,1,1) separately.

![Figure 13](images/Probability_and_Combinatorics_in_Python/figure-13.png)

**Figure 13.** With dp[0] = 1, coins outside count three unordered combinations; target outside counts five ordered sequences.

Both templates assume distinct positive denominations with unlimited reuse.

#### Counting DP cheat sheet

|**Problem type**|**Loop strategy**|
|---|---|
|Unbounded combinations|Items outside, amounts ascending|
|Unbounded permutations|Amounts outside, items inside|
|Each item usable once|Items outside, amounts descending|
|Grid paths|Traverse in dependency order|
|Sequence constraints|State includes relevant history|

**Practice:** LC 70 — Climbing Stairs; LC 91 — Decode Ways; LC 377 — Combination Sum IV; LC 518 — Coin Change II; LC 494 — Target Sum; LC 115 — Distinct Subsequences.

###### COMBINATORICS

## Pattern 11. Modular Combinatorics

**Recognition:** return the answer modulo 10⁹ + 7. Combinatorial answers grow rapidly; modular arithmetic keeps intermediates manageable.

```python
MOD = 10**9 + 7
(a + b) % MOD
(a - b) % MOD
(a * b) % MOD
pow(a, b, MOD)
# Incorrect in general for modular division:
(a // b) % MOD
# Modular division when inverse exists:
(a * pow(b, MOD - 2, MOD)) % MOD
```

For prime MOD and b not divisible by MOD, Fermat’s Little Theorem gives b⁻¹ ≡ b^(MOD−2) (mod MOD). For factorial precomputation:

C(n,r) ≡ n! × (r!)⁻¹ × ((n−r)!)⁻¹   (mod MOD)

#### Reusable factorial and inverse factorial template

```python
MOD = 10**9 + 7
class Combinatorics:
    def __init__(self, n):
        if not 0 <= n < MOD:
            raise ValueError("Require 0 <= n < MOD")
        self.fact = [1] * (n + 1)
        self.inv_fact = [1] * (n + 1)
        for i in range(1, n + 1):
            self.fact[i] = self.fact[i - 1] * i % MOD
        self.inv_fact[n] = pow(self.fact[n], MOD - 2, MOD)
        for i in range(n, 0, -1):
            self.inv_fact[i - 1] = self.inv_fact[i] * i % MOD
    def nCr(self, n, r):
        if r < 0 or r > n:
            return 0
        return (self.fact[n] * self.inv_fact[r]
                * self.inv_fact[n - r]) % MOD
math_util = Combinatorics(100_000)
print(math_util.nCr(5, 2))   # 10
print(math_util.nCr(10, 3))  # 120
print(math_util.nCr(100, 50))
```

Queries must use n within the precomputed range.

###### COMBINATORICS / CONTINUED

## Modular combinatorics: choosing an approach

|**Operation**|**Complexity**|
|---|---|
|Precomputation|O(N + log MOD)|
|Each nCr query|O(1)|
|Space|O(N)|
|**Situation**|**Preferred approach**|
|Small exact answer|math.comb(n, r)|
|Single manageable modular query|math.comb(n, r) % MOD|
|Many modular queries|Precomputed factorials|
|Small n, arbitrary modulus|Pascal’s Triangle DP|
|n ≥ prime modulus|Lucas’s Theorem or specialized methods|

**Practice:** LC 1922 — Count Good Numbers; LC 2400 — Number of Ways to Reach a Position After Exactly k Steps; LC 2514 — Count Anagrams; LC 1569 — Number of Ways to Reorder Array to Get Same BST.

###### PROBABILITY / FOUNDATIONS

## 6. Probability patterns

Combinatorics determines how many outcomes exist. Probability determines how likely those outcomes are.

#### Pattern 12. Basic and Conditional Probability

###### A. Equally likely outcomes

P(A) = Favorable outcomes / Total outcomes

Roll two fair, independent dice. What is the probability that the sum equals seven?

![Figure 14](images/Probability_and_Combinatorics_in_Python/figure-14.png)

**Figure 14.** Two-dice outcome space, with the six outcomes summing to seven highlighted. P(sum = 7) = 1/6 ≈ 16.67%.

```python
from fractions import Fraction
def dice_probability(target):
    favorable = 0
    for a in range(1, 7):
        for b in range(1, 7):
            if a + b == target:
                favorable += 1
    return Fraction(favorable, 36)
print(dice_probability(7))  # 1/6
```

Fraction is useful for exact rational probabilities.

###### PROBABILITY / CONTINUED

## Basic and conditional probability

#### B. Independent events

Events A and B are independent if one occurring does not change the probability of the other.

P(A ∩ B) = P(A)P(B)

Three independent fair coin tosses all heads: (1/2)³ = 1/8.

```python
def all_heads(n):
    return 0.5 ** n
```

#### C. Conditional probability

Use when new information changes the probability of an event.

P(A | B) = P(A ∩ B) / P(B),   P(B) > 0

A bag contains three red and two blue balls. Draw two balls without replacement.

![Figure 15](images/Probability_and_Combinatorics_in_Python/figure-15.png)

**Figure 15.** The probabilities change after the first draw. After a red, only two red balls remain out of four.

##### P(RR) = (3/5) × (2/4) = 3/10

```python
from fractions import Fraction
def probability_two_red(red, total):
    return Fraction(red, total) * Fraction(red - 1, total - 1)
print(probability_two_red(3, 5))  # 3/10
```

Assume a valid population of at least two balls.

###### PROBABILITY / CONTINUED

## Conditional probability and Bayes’ Theorem

#### D. Bayes’ Theorem

Bayes’ Theorem reverses conditional probability. For two mutually exclusive and exhaustive cases A and not A:

P(A | B) = P(B | A)P(A) / P(B)

P(B) = P(B | A)P(A) + P(B | Aᶜ)P(Aᶜ)

```python
def bayes(prior, likelihood, other_likelihood):
    evidence = (
        likelihood * prior
        + other_likelihood * (1 - prior)
    )
    return likelihood * prior / evidence
```

Assume evidence probability is nonzero. Bayes is useful for statistical inference and classification, though less frequent in standard DSA than basic conditional probability.

#### Pattern 13. Complement Probability

**Recognition:** at least one, collision, one or more successes, not all, or none. Calculate the simpler opposite event.

##### P(A) = 1 − P(Aᶜ)

For four fair coin tosses, directly counting exactly one, two, three and four heads is unnecessary. Subtract all tails:

##### P(at least one head) = 1 − (1/2)⁴ = 15/16

```python
def at_least_one_success(n, p):
    return 1 - (1 - p) ** n
print(at_least_one_success(4, 0.5))  # 0.9375
```

![Figure 16](images/Probability_and_Combinatorics_in_Python/figure-16.png)

**Figure 16.** Complement explorer at its original settings: four trials with 50% success per trial. The green segment represents at least one success.

###### PROBABILITY / CONTINUED

## Complement probability and the birthday problem

#### Classic application: Birthday problem

What is the probability that at least two people share a birthday in a group of n? Assume 365 equally likely days, independent birthdays and no leap days.

P(collision) = 1 − ∏ [(365−i)/365],   i = 0 to n−1

```python
def birthday_collision(n):
    if n > 365:
        return 1.0
    no_collision = 1.0
    for i in range(n):
        no_collision *= (365 - i) / 365
    return 1 - no_collision
```

![Figure 17](images/Probability_and_Combinatorics_in_Python/figure-17.png)

**Figure 17.** Shared birthday probability at selected group sizes, from one to sixty people. At 23 people it is approximately 50.73%.

Under these assumptions, just 23 people are enough for a shared birthday to be more likely than not.

###### PROBABILITY

## Pattern 14. Binomial and Hypergeometric Probability

#### A. Binomial probability

**Recognition:** n independent trials, two possible categories (success or failure), constant success probability p, exactly k successes.

P(X=k) = C(n,k) pᵏ (1−p)ⁿ⁻ᵏ

Example: exactly three heads in five fair coin tosses. There are C(5,3) = 10 ways to choose the positions of heads.

P(X=3) = C(5,3) × (0.5)³ × (0.5)² = 10/32 = 0.3125

```python
from math import comb
def binomial_probability(n, k, p):
    if k < 0 or k > n:
        return 0.0
    return comb(n, k) * p ** k * (1 - p) ** (n - k)
print(binomial_probability(5, 3, 0.5))  # 0.3125
```

![Figure 18](images/Probability_and_Combinatorics_in_Python/figure-18.png)

**Figure 18.** Binomial distribution explorer at n = 5, p = 0.5, k = 3. Highlighted bar: exactly three successes. Mean = np and variance = np(1−p).

###### PROBABILITY / CONTINUED

## Hypergeometric probability

#### B. Sampling without replacement

Use hypergeometric probability when sampling without replacement from a finite population. N is population size, K is number of successes in the population, n is sample size, and k is desired successes.

P(X=k) = C(K,k) C(N−K,n−k) / C(N,n)

Example: a bag has five red and three blue balls. Select three without replacement. Exactly two red balls:

P(X=2) = C(5,2) C(3,1) / C(8,3) = 30/56 = 15/28

```python
from math import comb
from fractions import Fraction
def hypergeometric(N, K, n, k):
    if k < max(0, n - (N - K)) or k > min(K, n):
        return Fraction(0)
    favorable = comb(K, k) * comb(N - K, n - k)
    total = comb(N, n)
    return Fraction(favorable, total)
print(hypergeometric(8, 5, 3, 2))  # 15/28
```

Assume valid population and sample sizes.

#### Binomial versus hypergeometric

|**Property**|**Binomial**|**Hypergeometric**|
|---|---|---|
|Trials|Independent|Generally dependent|
|Replacement|With replacement or independent trials|Without replacement|
|Success probability|Constant|Changes after selections|
|Example|Coin tosses|Drawing cards|

###### PROBABILITY

## Pattern 15. Expected Value

**Recognition:** expected operations, average reward, expected score or attempts, or expected value of a random variable.

##### E[X] = Σ xP(X=x)

A fair six-sided die has expected value (1+2+3+4+5+6)/6 = 3.5. The expectation need not be a possible individual outcome.

```python
def expected_value(values, probabilities):
    return sum(value * p
               for value, p in zip(values, probabilities))
values = [1, 2, 3, 4, 5, 6]
probabilities = [1 / 6] * 6
print(expected_value(values, probabilities))  # About 3.5
```

#### Linearity of expectation

E[X+Y] = E[X] + E[Y]

This holds even when X and Y are dependent. For 100 fair coin tosses, define indicator Xᵢ = 1 for heads and 0 otherwise. Each E[Xᵢ] = 0.5, so expected total heads = 50.

```python
def expected_successes(n, p):
    return n * p
```

#### Advanced application: Expected equal pairs

For n independent uniformly random integers from 1 to m, each pair matches with probability 1/m. By linearity, E[equal pairs] = C(n,2)/m.

```python
from math import comb
def expected_equal_pairs(n, m):
    return comb(n, 2) / m
print(expected_equal_pairs(10, 5))  # 9.0
```

#### Expected trials until first success

For independent trials with constant success probability p > 0, E[X] = 1/p. Example: expected rolls of a fair die until a six = 6. This is the geometric distribution.

###### PROBABILITY

## Pattern 16. Probability Dynamic Programming

**Recognition:** multistep random events, future probabilities depend on current state, weighted transitions, probability of reaching a target.

dp[next state] += dp[current state] × P(transition)

Counting DP adds valid ways. Probability DP adds the probability mass of valid transitions.

#### Example: LC 688 — Knight Probability in Chessboard

A knight on an n × n board uniformly chooses one of eight possible moves, even if that move leaves the board. Find the probability it remains after k moves.

![Figure 19](images/Probability_and_Combinatorics_in_Python/figure-19.png)

**Figure 19.** Eight possible moves from a central square on a 5 × 5 board, each with probability 1/8.

```python
def knightProbability(n, k, row, column):
    moves = [(2, 1), (2, -1), (-2, 1), (-2, -1),
             (1, 2), (1, -2), (-1, 2), (-1, -2)]
    dp = [[0.0] * n for _ in range(n)]
    dp[row][column] = 1.0
    for _ in range(k):
        next_dp = [[0.0] * n for _ in range(n)]
        for r in range(n):
            for c in range(n):
                if dp[r][c] == 0:
                    continue
                for dr, dc in moves:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n:
                        next_dp[nr][nc] += dp[r][c] / 8
        dp = next_dp
    return sum(map(sum, dp))
```

###### PROBABILITY / CONTINUED

## Probability DP and randomized sampling

#### How knight probability works

- Start with probability 1 at the initial position.

- Distribute each position’s mass across eight moves.

- Ignore probability for moves outside the board.

- Repeat for k moves, then sum remaining probability.

**Complexity:** O(k × n²) time and O(n²) space (eight moves is a constant).

|**Counting DP**|**Probability DP**|
|---|---|
|Initial count = 1|Initial probability = 1.0|
|Add counts|Add weighted probabilities|
|Usually integers|Usually floats or fractions|
|Counts may grow rapidly|Total probability mass ≤ 1|
|May require modulo|May require numerical tolerance|

**Practice:** LC 688 — Knight Probability in Chessboard; LC 808 — Soup Servings; LC 837 — New 21 Game; LC 1230 — Toss Strange Coins.

#### Pattern 17. Randomized Sampling

**Recognition:** select uniformly at random, sample a stream of unknown length, select by weights, or sample without storing everything.

###### A. Reservoir Sampling

Select a single element uniformly from an unknown-length stream in constant extra space. At the ith arrival replace the current sample with probability 1/i.

![Figure 20](images/Probability_and_Combinatorics_in_Python/figure-20.png)

**Figure 20.** Replacement probabilities for arrivals A through E. After five arrivals, each item has a 1/5 chance of being selected.

```python
import random
```

```python
def reservoir_sample(stream):
    result = None
    for i, item in enumerate(stream, start=1):
        if random.randrange(i) == 0:
            result = item
    return result
```

## Randomized sampling: proof and weights

#### Why reservoir sampling works

The ith element must be selected at arrival and survive until the nth arrival. Its probability is:

(1/i) × [i/(i+1)] × [(i+1)/(i+2)] × ··· × [(n−1)/n] = 1/n

Every element therefore has an equal probability of being selected.

**Complexity:** O(n) time, O(1) space.

#### B. Weighted Random Sampling

Items with weights [1, 3, 2] have probabilities [1/6, 3/6, 2/6]. Combine probability, prefix sum and binary search.

![Figure 21](images/Probability_and_Combinatorics_in_Python/figure-21.png)

**Figure 21.** Weighted selection intervals with cumulative endpoints [1, 4, 6]. A uniform integer from 1 to 6 selects A, B, or C.

```python
import random
from itertools import accumulate
from bisect import bisect_left
class Solution:
    def __init__(self, w):
        self.prefix = list(accumulate(w))
    def pickIndex(self):
        target = random.randint(1, self.prefix[-1])
        return bisect_left(self.prefix, target)
```

Assumes nonnegative integer weights with at least one positive weight.

**Complexity:** O(n) preprocessing, O(log n) per selection, O(n) space. **Practice:** LC 382 — Linked List Random Node; LC 398 — Random Pick Index; LC 528 — Random Pick with Weight; LC 384 — Shuffle an Array.

###### ADVANCED APPLICATIONS

## 7. Advanced mathematical patterns

|**Pattern**|**Formula / idea**|**Application**|
|---|---|---|
|Derangements|Dₙ = (n−1)(Dₙ₋₁ + Dₙ₋₂)|No element in its original position|
|Circular permutations|(n−1)!|Arrangements equivalent under rotation|
|Multinomial coefficient|n! / (n₁! n₂! ··· nₖ!)|Multiple identical groups|
|Pigeonhole Principle|At least ceil(n/k)|Guaranteed occupancy / collisions|
|Geometric distribution|(1−p)^(k−1) p|First success on kth trial|
|Lucas’s Theorem|Base-prime decomposition of nCr|Large modular combinations|
|Monte Carlo simulation|Random sampling|Approximate probabilities|

#### Example: Derangements

Count permutations in which no element remains in its original position.

```python
def derangements(n):
    if n == 0:
        return 1
    prev2, prev1 = 1, 0
    for i in range(2, n + 1):
        prev2, prev1 = prev1, (i - 1) * (prev1 + prev2)
    return prev1
print(derangements(4))  # 9
```

**Complexity:** O(n) time, O(1) auxiliary variables.

#### Example: Monte Carlo simulation

```python
import random
def estimate_dice_probability(trials=100_000):
    success = 0
    for _ in range(trials):
        a = random.randint(1, 6)
        b = random.randint(1, 6)
        if a + b == 7:
            success += 1
    return success / trials
print(estimate_dice_probability())  # Approximately 0.1667
```

Simulation approximates probability; prefer exact mathematics or DP when exact results are required.

###### ADVANCED APPLICATIONS

## 8. Combining with other DSA techniques

|**Combined technique**|**Application**|**Example**|
|---|---|---|
|Hashing + Combinatorics|Equal pairs or groups|LC 1512|
|Prefix Sum + Probability|Weighted sampling|LC 528|
|Binary Search + Inclusion-Exclusion|Find kth valid number|LC 1201|
|DP + Combinatorics|Constrained sequences|LC 518|
|Backtracking + Combinatorics|Generate arrangements|LC 46|
|Bit Manipulation + Combinatorics|Count subsets|LC 1863|
|Trees + Combinatorics|Count possible BSTs|LC 96|
|Graphs + Probability|Random graph traversal|LC 1377|
|Number Theory + Combinatorics|Modular combinations|LC 2514|
|Sliding Window + Combinatorics|Count constrained subarrays|LC 2537|

#### Example: LC 1863 — Sum of All Subset XOR Totals

Brute force generates all 2ⁿ subsets. Consider each bit independently: if the bit occurs in at least one element, exactly half of all subsets have that bit set in their XOR. For a nonempty array:

Answer = (nums₁ | nums₂ | ··· | numsₙ) × 2ⁿ⁻¹

```python
def subsetXORSum(nums):
    if not nums:
        return 0
    bitwise_or = 0
    for num in nums:
        bitwise_or |= num
    return bitwise_or * (1 << (len(nums) - 1))
```

**Complexity:** O(n) arithmetic/bitwise operations and O(1) auxiliary variables.

This replaces exponential brute force with mathematical reasoning.

## 9. General problem-solving framework

![Figure 22](images/Probability_and_Combinatorics_in_Python/figure-22.png)

**Figure 22.** Eight-step process for recognizing and solving counting and probability problems.

#### Mathematical optimization hierarchy

|**Approach**|**Typical cost**|
|---|---|
|Direct mathematical formula|Often very efficient|
|Precomputed formula|O(1) per query|
|Frequency-based counting|O(n)|
|Dynamic Programming|Polynomial, depending on states|
|Backtracking|Often exponential|
|Generate all permutations|O(n × n!)|

## Growth rates and common mistakes

![Figure 23](images/Probability_and_Combinatorics_in_Python/figure-23.png)

**Figure 23.**

###### Figure 23. Comparative growth of n, n², 2ⁿ and n! for n = 1 through 7, on a common linear scale.

The number of possible outcomes grows much faster than the input size. Mathematical shortcuts can avoid expensive enumeration.

#### 10. Common mistakes and pitfalls

|**Mistake**|**Correct approach**|
|---|---|
|Permutations when order does not matter|Use combinations|
|Counting (i,j) and (j,i) separately|Use unordered pair counting|
|Treat duplicate values as distinct|Group by frequency when outcomes require unique values|
|Assume dependent events are independent|Use conditional probability|
|Favorable/total for unequal outcomes|Sum individual outcome probabilities|
|Forget empty subset|Use 2ⁿ unless excluded|
|Forget dp[0] = 1|Count empty construction as one way|
|Normal division after modular reduction|Use modular inverse when it exists|
|Double count overlapping sets|Use Inclusion-Exclusion|
|Enumerate all outcomes unnecessarily|Use a formula or DP|
|Incorrect DP loop order|Check order and reuse|
|Floats for exact integer division|Use // or Fraction|
|Assume every probability is binomial|Check independence and constant p|

## Common mistakes: worked examples

#### 1. Ordered versus unordered pairs

```python
n = 5
ordered_pairs = n * (n - 1)          # 20
unordered_pairs = n * (n - 1) // 2   # 10
```

This distinction frequently appears in array and hashing problems.

#### 2. Incorrect factorial division

```python
from math import factorial
# Avoid floating-point conversion
result = factorial(100) / factorial(50)
# Exact integer result
result = factorial(100) // factorial(50)
```

Python integers support arbitrary precision; floats have limited precision.

#### 3. Confusing at least and exactly

P(X ≥ k) = Σ P(X=i),   i = k to n

P(X=k) = C(n,k) pᵏ (1−p)ⁿ⁻ᵏ   (binomial)

These are different questions.

#### 4. Assuming all combinations are equally probable

Favorable outcomes divided by total outcomes only works if underlying outcomes are equally likely. The possible sums of two dice are 2 through 12, but the eleven sums are not equally probable.

###### REVISION TOOLKIT

## 11. Master Python template library

Templates 1–8: exact counting.

```python
from math import factorial, comb, perm, prod
from collections import Counter
MOD = 10**9 + 7
# 1. Factorial
def count_factorial(n):
    return factorial(n)
# 2. Permutations
def count_permutations(n, r):
    return perm(n, r)
# 3. Combinations
def count_combinations(n, r):
    if r < 0 or r > n:
        return 0
    return comb(n, r)
# 4. Count unordered pairs
def count_pairs(n):
    return n * (n - 1) // 2
# 5. Count subsets
def count_subsets(n):
    return 1 << n
# 6. Count identical groups
def count_identical_groups(nums, k):
    freq = Counter(nums)
    return sum(comb(f, k) for f in freq.values())
# 7. Count unique arrangements
def count_unique_arrangements(nums):
    freq = Counter(nums)
    return factorial(len(nums)) // prod(
        factorial(f) for f in freq.values()
    )
# 8. Stars and Bars
def stars_and_bars(n, k):
    return comb(n + k - 1, k - 1)
```

###### REVISION TOOLKIT

## Master Python templates, continued

Templates 9–15: grid paths, modular arithmetic, probability and DP. Uses imports and MOD from the preceding page.

```python
# 9. Grid paths
def grid_paths(m, n):
    return comb(m + n - 2, m - 1)
# 10. Catalan numbers
def catalan(n):
    return comb(2 * n, n) // (n + 1)
# 11. Modular inverse
def mod_inverse(x):
    if x % MOD == 0:
        raise ValueError("Inverse does not exist")
    return pow(x, MOD - 2, MOD)
# 12. Binomial probability
def binomial(n, k, p):
    if k < 0 or k > n:
        return 0.0
    return comb(n, k) * p**k * (1-p)**(n-k)
# 13. Complement probability
def at_least_one(n, p):
    return 1 - (1 - p)**n
# 14. Expected value
def expectation(values, probabilities):
    return sum(x * p for x, p in zip(values, probabilities))
# 15. Unbounded counting DP
def count_ways(target, nums):
    dp = [0] * (target + 1)
    dp[0] = 1
    for num in nums:
        for x in range(num, target + 1):
            dp[x] += dp[x - num]
    return dp[target]
```

Templates assume valid mathematical inputs, positive group counts and grid dimensions, and distinct positive denominations for unbounded counting DP.

###### REVISION TOOLKIT

## 12. Time and space complexity cheat sheet

|**Pattern**|**Time**|**Auxiliary space**|
|---|---|---|
|Multiplication Rule|O(k)|O(1)|
|Iterative Factorial|O(n)|O(1)|
|Iterative nPr|O(r)|O(1)|
|Iterative nCr|O(min(r,n−r))|O(1)|
|Frequency-Based Counting|O(n) expected|O(k)|
|Subset Generation|O(n × 2ⁿ)|O(n × 2ⁿ) including output|
|Permutation Generation|O(n × n!)|O(n × n!) including output|
|Grid Paths DP|O(mn)|O(n)|
|Catalan DP|O(n²)|O(n)|
|Inclusion-Exclusion|O(k × 2ᵏ)|O(k)|
|Counting DP|Problem dependent|Problem dependent|
|Precomputed nCr|O(1) per query|O(N)|
|Probability DP|States × transitions|State dependent|
|Reservoir Sampling|O(n)|O(1)|
|Weighted Random Sampling|O(log n) per query|O(n)|

Here k represents groups, choices or conditions depending on the pattern. These are conventional arithmetic-operation complexities. Very large Python integers require extra time and memory; arithmetic is not literally constant time.

###### PRACTICE / LEVELS 1–2

## 13. Pattern-based LeetCode practice roadmap

Solve problems pattern by pattern rather than randomly. Start with foundations, then gradually introduce more advanced counting and probability. Use the boxes to track completed problems.

![Figure 24](images/Probability_and_Combinatorics_in_Python/figure-24.png)

**Figure 24.** Printable version of the original progress tracker, at its default state. Mark problems completed in the tables below.

**Level 1 — Mathematical foundations**

|**Done**|**LeetCode problem**|**Difficulty**|**Pattern**|
|---|---|---|---|
|☐|1512. Number of Good Pairs|Easy|Frequency counting|
|☐|118. Pascal’s Triangle|Easy|Combinations|
|☐|119. Pascal’s Triangle II|Easy|Combinations|
|☐|62. Unique Paths|Medium|Grid counting|
|☐|70. Climbing Stairs|Easy|Counting DP|
|☐|1863. Sum of All Subset XOR Totals|Easy|Subset counting|

#### Level 2 — Permutations and selections

|**Done**|**LeetCode problem**|**Difficulty**|**Pattern**|
|---|---|---|---|
|☐|46. Permutations|Medium|Permutations|
|☐|47. Permutations II|Medium|Duplicates|
|☐|77. Combinations|Medium|Selections|
|☐|78. Subsets|Medium|Include / Exclude|
|☐|90. Subsets II|Medium|Duplicate subsets|
|☐|22. Generate Parentheses|Medium|Catalan structures|
|☐|96. Unique Binary Search Trees|Medium|Catalan numbers|

###### PRACTICE / LEVELS 3–4

## Practice roadmap, continued

#### Level 3 — Counting optimizations

|**Done**|**LeetCode problem**|**Difficulty**|**Pattern**|
|---|---|---|---|
|☐|1010. Pairs of Songs With Total Durations Divisible by 60|Medium|Hashing|
|☐|2364. Count Number of Bad Pairs|Medium|Complement counting|
|☐|923. 3Sum With Multiplicity|Medium|Frequency counting|
|☐|1641. Count Sorted Vowel Strings|Medium|Stars and Bars|
|☐|2537. Count the Number of Good Subarrays|Medium|Sliding window|
|☐|1201. Ugly Number III|Medium|Inclusion-Exclusion|
|☐|2929. Distribute Candies Among Children II|Medium|Bounded distributions|

**Level 4 — Counting Dynamic Programming**

|**Done**|**LeetCode problem**|**Difficulty**|**Pattern**|
|---|---|---|---|
|☐|63. Unique Paths II|Medium|Constrained paths|
|☐|91. Decode Ways|Medium|Sequence DP|
|☐|377. Combination Sum IV|Medium|Ordered counting|
|☐|518. Coin Change II|Medium|Unordered counting|
|☐|494. Target Sum|Medium|Subset DP|
|☐|115. Distinct Subsequences|Hard|String DP|
|☐|1155. Number of Dice Rolls With Target Sum|Medium|Counting DP|

###### PRACTICE / LEVELS 5–6

## Practice roadmap, continued

#### Level 5 — Modular combinatorics

|**Done**|**LeetCode problem**|**Difficulty**|**Pattern**|
|---|---|---|---|
|☐|1922. Count Good Numbers|Medium|Modular exponentiation|
|☐|2400. Number of Ways to Reach a Position After Exactly k<br>Steps|Medium|nCr|
|☐|2514. Count Anagrams|Hard|Multinomial|
|☐|1569. Number of Ways to Reorder Array to Get Same BST|Hard|Tree combinatorics|
|☐|60. Permutation Sequence|Hard|Factorial counting|

#### Level 6 — Probability and randomized algorithms

|**Done**|**LeetCode problem**|**Difficulty**|**Pattern**|
|---|---|---|---|
|☐|382. Linked List Random Node|Medium|Reservoir sampling|
|☐|398. Random Pick Index|Medium|Reservoir sampling|
|☐|528. Random Pick with Weight|Medium|Weighted sampling|
|☐|384. Shuffle an Array|Medium|Uniform shuffling|
|☐|688. Knight Probability in Chessboard|Medium|Probability DP|
|☐|808. Soup Servings|Medium|Probability DP|
|☐|837. New 21 Game|Medium|Probability DP|
|☐|1230. Toss Strange Coins|Medium|Probability DP|

The roadmap emphasizes pattern coverage and learning progression rather than company-specific interview frequency. Problem links open LeetCode searches.

###### PRACTICE / QUIZ

## 14. Pattern recognition exercises

Identify the correct technique before writing code. Mark one choice per question, then check the answer key.

![Figure 25](images/Probability_and_Combinatorics_in_Python/figure-25.png)

**Figure 25.** Static quiz progress and score field, replacing the interactive question navigation.

###### 1. Select 4 students from a group of 10 students.

☐ A. Permutation    ☐ B. Combination    ☐ C. Stars and Bars    ☐ D. Catalan numbers

###### 2. Assign gold, silver and bronze medals to 8 participants.

☐ A. Combination    ☐ B. Subset counting    ☐ C. Permutation    ☐ D. Counting DP

###### 3. Count all unique arrangements of the string AABB.

☐ A. 2ⁿ    ☐ B. n!    ☐ C. Inclusion-Exclusion    ☐ D. Multinomial counting

###### 4. Distribute 10 identical candies among 4 children, allowing empty allocations.

- ☐ A. Stars and Bars    ☐ B. Permutation    ☐ C. Catalan numbers    ☐ D. Conditional probability

###### 5. Count integers divisible by 3 or 7 between 1 and N.

- ☐ A. Multiplication rule    ☐ B. Inclusion-Exclusion    ☐ C. Binomial probability    ☐ D. Reservoir sampling

###### PRACTICE / QUIZ

## Pattern recognition exercises, continued

###### 6. Find the probability of at least one six in 10 die rolls.

☐ A. Catalan numbers    ☐ B. Hypergeometric    ☐ C. Complement probability    ☐ D. Permutation

###### 7. Find the probability of exactly 4 heads in 10 fair coin tosses.

☐ A. Binomial probability    ☐ B. Hypergeometric    ☐ C. Expected value    ☐ D. Stars and Bars

###### 8. Count valid arrangements of n opening and n closing parentheses.

☐ A. Factorial    ☐ B. Subset counting    ☐ C. Stars and Bars    ☐ D. Catalan numbers

###### 9. Count paths through a grid containing blocked cells.

☐ A. Simple nCr    ☐ B. Permutation    ☐ C. Counting DP    ☐ D. Multiplication rule

###### 10. Select a uniformly random element from a stream of unknown length using constant space.

☐ A. Reservoir sampling    ☐ B. Conditional probability    ☐ C. Catalan numbers    ☐ D. Prefix Sum

#### Answer key

|**#**|**Correct answer**|**Why**|
|---|---|---|
|1|B. Combination|Order does not matter. C(10,4) = 210.|
|2|C. Permutation|Medal positions are distinct. P(8,3) = 336.|
|3|D. Multinomial counting|Divide 4! by 2! × 2! to get 6.|
|4|A. Stars and Bars|Use C(13,3) = 286.|
|5|B. Inclusion-Exclusion|Count multiples of 3 and 7, then subtract multiples of 21.|
|6|C. Complement probability|Calculate 1 − (5/6)¹⁰ instead of summing all successful cases.|
|7|A. Binomial probability|Independent trials, constant p: C(10,4) × 0.5¹⁰.|
|8|D. Catalan numbers|Every prefix must have at least as many opening as closing parentheses.|
|9|C. Counting DP|Obstacles add constraints not captured by the unrestricted grid formula.|
|10|A. Reservoir sampling|Replace the current sample with probability 1/i at arrival i.|

###### QUICK REFERENCE

## 15. Final revision cheat sheet

|**If the problem asks...**|**Think...**|
|---|---|
|Arrange n distinct elements|n!|
|Select r elements, order matters|nPr|
|Select r elements, order does not matter|nCr|
|Count all subsets|2ⁿ|
|Count identical pairs|f(f−1)/2|
|Repeated-element arrangements|n! / product of fᵢ!|
|Distribute n identical objects into k groups|C(n+k−1,k−1)|
|Count unrestricted grid paths|C(m+n−2,m−1)|
|Count balanced structures|Catalan numbers|
|Count overlapping conditions|Inclusion-Exclusion|
|Count constrained outcomes|Dynamic Programming|
|Large combinations modulo a prime|Factorial + Modular Inverse|
|Find at least one success|Complement|
|Exactly k independent successes|Binomial|
|Sample without replacement|Hypergeometric|
|Average number of events|Linearity of expectation|
|Multistep random outcomes|Probability DP|
|Uniformly sample a stream|Reservoir Sampling|
|Sample with unequal weights|Prefix Sum + Binary Search|

## 16. Recommended learning priority

![Figure 26](images/Probability_and_Combinatorics_in_Python/figure-26.png)

**Figure 26.** Four learning stages, with relative emphasis reproduced from the original guide. Bar lengths are illustrative priorities, not measured statistics.

#### 17. Final mental model

|**Rule**|**Technique**|
|---|---|
|1. OR (disjoint cases)|Addition|
|2. AND (compatible choices)|Multiplication|
|3. Order matters|Permutation|
|4. Order does not matter|Combination|
|5. Include or exclude|Subset counting|
|6. Repeated elements|Frequency-based counting|
|7. Overlapping conditions|Inclusion-Exclusion|
|8. At least one|Complement|
|9. Complex constraints|Dynamic Programming|
|10. Expected count|Linearity of expectation|

###### Before generating all possible outcomes, ask yourself whether you can count them

**mathematically instead.** That observation can transform an O(n!), O(2ⁿ), or O(n²) brute-force solution into an efficient mathematical, hashing or dynamic programming solution.
