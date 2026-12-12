# Modern Python Toolkit

Python features that make LLD code shorter and safer in interviews.

| # | Topic | Why it matters in LLD |
|---|---|---|
| 1 | **`@dataclass`** (`field`, `default_factory`, `frozen=True`, `__post_init__`) | Cuts out repetitive model code: write `Order`, `Item` and `User` in seconds in a machine-coding round. |
| 2 | **`Enum`** (`Enum`, `auto()`, `StrEnum`) | Fixed sets of values such as `OrderStatus`, `VehicleType`, `Direction`. Almost every LLD problem has one; the basis of state machines. |
| 3 | **Type hints** (`list[int]`, `Optional` / `X \| None`, `Union`, `Callable`, forward references, `from __future__ import annotations`) | Makes the design readable without a UML diagram. Interviewers read the method signatures. |
| 4 | **`Protocol`** (vs `ABC`) | Structural typing: an interface without inheritance. Know when to choose it over an `ABC`. |
| 5 | **`@property`, `@classmethod`, `@staticmethod`** | Controlled access to attributes, alternative constructors (`from_dict`), factory methods. |
| 6 | **Dunder methods** (`__repr__`, `__eq__`, `__hash__`, `__lt__`, `__str__`) | Objects you can use as dict keys or in sets, compare and sort, and that print clearly when debugging. |
| 7 | **`__slots__`** (brief) | Memory and attribute safety; occasional follow-up question. |
| 8 | **Useful stdlib for machine coding** (`collections`: `defaultdict`, `deque`, `OrderedDict`; `heapq`; `uuid`; `datetime`) | Data structures LLD problems need: LRU caches, queues, priority schedulers. |

Points 1–4 matter most.

Not here: thread-safety tools (`threading.Lock`) → `5. Concurrency`; design-pattern code → `4. Design Patterns`.
