# Example: teaching CPU cache

## Learning gap

A chapter explains caching in prose but lacks diagrams. The learner must understand why caches exist, memory hierarchy, locality, cache lines, hits and misses, placement, and basic performance consequences.

## Visual sequence

1. **Memory hierarchy** — registers, L1, L2, L3, RAM, storage. Emphasize relative latency, capacity, and proximity; avoid universal fixed numbers.
2. **Lookup path** — CPU request checks cache levels before main memory.
3. **Cache line** — nearby bytes move together; connect this to spatial locality.
4. **Placement** — compare direct-mapped and set-associative caches.
5. **Trade-off** — hit rate, size, associativity, latency, power, and complexity.
6. **Coherence** — introduce multicore states only after basic caching is understood.

Prefer generated diagrams for items 1–4 because they can match the exact chapter terminology. Retrieve authoritative external visuals only when a canonical vendor architecture or measured latency chart is needed.

## Teaching sequence

### Intuition

The CPU can execute operations much faster than main memory can supply data. Small, fast caches keep recently or nearby used data closer to the CPU.

### Precision

Define cache line, tag, index, offset, hit, miss, temporal locality, spatial locality, associativity, replacement, and write policy using the chapter's terminology.

### Prediction

Ask: “After the first access to a sequential array, which later accesses are likely to benefit, and why?”

### Worked example

Calculate average memory access time from stated hit rates and latencies. Keep assumptions explicit.

### Misconception

Incorrect: “A cache hit means the value was found somewhere in RAM.”

Correction: A hit means the requested block was found in the cache level being checked; RAM access may therefore be avoided.

### Transfer

Compare sequential array traversal and pointer-heavy linked-list traversal. Ask the learner to predict locality and explain the likely performance difference without asserting that one is always faster in every workload.

### Delayed retrieval

Ask the learner to draw the hierarchy and explain temporal and spatial locality without notes.
