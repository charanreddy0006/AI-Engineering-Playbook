# Python Runtime, Object Model and Memory

## Execution model
A simplified CPython pipeline parses source into an AST, compiles it into code objects
and bytecode, then evaluates bytecode in the Python virtual machine. Built-in operations
often delegate to optimized C implementations. Bytecode is version-specific; inspect it,
but do not make application logic depend on opcode names.

```python
import dis

def normalize(value: str) -> str:
    return value.strip().lower()

dis.dis(normalize)
```

## Names, identity and equality
Names bind to objects. `==` compares values; `is` compares identity. Use `is None` for
the singleton `None`; do not use identity to compare ordinary strings or numbers.

## Mutability and aliasing
A shallow copy duplicates only the outer container. Nested objects remain shared.
A deep copy recursively copies many nested objects, but may be expensive or unsuitable
for external resources. Prefer immutable value objects or explicit field-level copies.

```python
import copy
original = {"metadata": {"source": "feed"}}
shallow = original.copy()
deep = copy.deepcopy(original)
shallow["metadata"]["source"] = "changed"
assert original["metadata"]["source"] == "changed"
assert deep["metadata"]["source"] == "feed"
```

## Memory management
CPython primarily uses reference counting, supplemented by cyclic garbage collection.
Other Python implementations may differ. Releasing an object does not guarantee RSS
immediately returns to the operating system. Reachable objects retained in caches,
global registries, queues or request histories are common sources of memory growth.

Use `tracemalloc` to inspect Python allocations; use process-level metrics for total RSS.
Measure with a representative workload before optimizing. Stream large datasets and
bound caches/queues rather than assuming generators alone solve memory problems.

## Exercises
1. Demonstrate `id`, `is` and `==`.
2. Compare shallow and deep copy on a nested structure.
3. Compare eager loading with batch streaming using `tracemalloc`.
4. Explain why process RSS may remain high after objects are released.
