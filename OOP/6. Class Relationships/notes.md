# Class Relationships

How classes connect to each other. Once you have the classes, the next
question is "how do they relate?" These are the six relationships to know.

---

## 1. Class-level vs Object-level Relationships

The six relationships split into two groups.

```
                        Class Relationships
                                │
            ┌───────────────────┴───────────────────┐
            ▼                                       ▼
     CLASS-LEVEL (static)                  OBJECT-LEVEL (dynamic)
     between types: "is-a"                 between instances: "has-a / uses-a"
            │                                       │
     ┌──────┴──────┐                 ┌──────────┬───┴───────┬─────────────┐
     ▼             ▼                 ▼          ▼           ▼             ▼
 Inheritance  Realization       Dependency  Association  Aggregation  Composition
  (is-a)     (implements)        (uses)      (knows)     (has,shared)  (owns)
                                                └───────────┴─────────────┘
                                                      "has-a" family
```

### Class-level (between types)

- **Members:** Inheritance, Realization.
- **Where they live:** in the class definition, e.g. `class Car(Vehicle)`.
- **When they're fixed:** when the class is written. A `Car` can't stop being a `Vehicle` at runtime.
- **Multiplicity:** none. "A Car is 3 Vehicles" makes no sense.
- **What they say:** *every* instance of `Car` is a `Vehicle`: a rule about the type.

### Object-level (between instances)

- **Members:** Dependency, Association, Aggregation, Composition.
- **Where they live:** in attributes or method parameters that hold references to other objects.
- **When they're fixed:** set up at runtime and can change (swap a player, add a room, pass a different strategy).
- **Multiplicity:** yes (`1`, `*`, `1..*`). One Customer has many Orders.
- **What they say:** *this* object is linked to *that* object.

#### The "has-a" family

Association, aggregation and composition are all "has-a". They differ only in ownership.

```
                    Association  (A holds a reference to B)
                         │
           ┌─────────────┴─────────────┐
           ▼                           ▼
      Aggregation                 Composition
  (B shared, lives alone)    (B owned, dies with A)
   Team ◇── Player            House ◆── Room
```

### Side-by-side

| | Class-level | Object-level |
|---|---|---|
| Members | Inheritance, Realization | Dependency, Association, Aggregation, Composition |
| Question it answers | "What *is* it?" | "What does it *have / use*?" |
| Set up | When the class is defined | At runtime, by passing or creating objects |
| Can change at runtime? | No | Yes |
| Multiplicity | No | Yes |
| Coupling | Strongest (child depends on parent's internals) | Weaker (only on the other object's interface) |

### Nuances

- **Dependency sits on the edge.** Usually object-level (A uses a B instance in a method), but A can
  also depend on B as a *class*, e.g. calling `B.create()` without holding any B object.
- **In Python, classes are objects too**, so you *could* change a class's bases at runtime. That's a
  hack; in design discussions treat inheritance as fixed.
- **"Composition over inheritance"** (see Interview cheat sheet) is really "prefer object-level over class-level":
  it makes behaviour swappable at runtime and less tightly coupled.

---

## 2. The Big Chart

| Relationship | Meaning | Phrase | Lifetime tied? | UML arrow |
|---|---|---|---|---|
| **Dependency** | A *uses* B briefly | "uses-a (temporarily)" | No | `A - - - -> B` (dashed, open head) |
| **Association** | A *knows* B | "has-a / knows-a" | No | `A ---------> B` (solid line) |
| **Aggregation** | A *has* B, B can live alone | "has-a (shared part)" | No | `A <>-------- B` (hollow diamond on A) |
| **Composition** | A *owns* B, B dies with A | "part-of (owned part)" | **Yes** | `A <#>------- B` (filled diamond on A) |
| **Inheritance** | A *is a* B | "is-a" | — | `A ---------|> B` (solid, hollow triangle) |
| **Realization** | A *implements* interface B | "can-do / implements" | — | `A - - - - -|> B` (dashed, hollow triangle) |

---

## 3. Strength Chart (weakest → strongest coupling)

```
 weak                                                             strong
  │                                                                  │
  ▼                                                                  ▼
Dependency ──► Association ──► Aggregation ──► Composition ──► Inheritance
 (uses)         (knows)          (has, shared)    (owns)          (is)
└──────────────────────── object-level ──────────────────────┘  └ class-level ┘
```

Rule of thumb: **pick the weakest relationship that still works.** Weaker = easier to change.

---

## 4. Multiplicity

Written at the ends of a line: how many of each side.

| Notation | Meaning | Example |
|---|---|---|
| `1` | exactly one | Order → 1 Customer |
| `0..1` | zero or one | Person → 0..1 Passport |
| `*` or `0..*` | any number | Customer → * Orders |
| `1..*` | at least one | House → 1..* Rooms |

```
Customer 1 ──────── * Order 1 ◆──────── 1..* OrderItem
```

---

## 5. How to decide (flowchart)

```
Does A only use B inside one method?
 ├─ yes ──► Dependency
 └─ no  ──► Is A a kind of B?
             ├─ yes ──► Is B only a contract (ABC/Protocol)?
             │           ├─ yes ──► Realization
             │           └─ no  ──► Inheritance
             └─ no  ──► A stores B. Is it a whole–part?
                         ├─ no  ──► Association
                         └─ yes ──► Does B die when A dies (A creates it)?
                                     ├─ yes ──► Composition
                                     └─ no  ──► Aggregation
```

---

## 6. Python-specific notes

- Python has no real ownership: "composition" means *nobody else holds a reference*,
  so the garbage collector frees the part with the whole.
- Aggregation vs composition in code is mostly **where the part is created**:
  passed in → aggregation, built inside → composition.
- Use string type hints (`"Student"`) or `from __future__ import annotations` for
  classes referenced before they're defined (common in two-way associations).

---

## 7. Interview cheat sheet

- Say the relationship out loud: "Order **owns** its OrderItems — composition —
  but only **references** the Customer — association."
- Aggregation vs composition test: **"If I delete the whole, does the part still make sense?"**
- **Composition over inheritance** (favourite follow-up): inheritance locks behaviour at
  class-definition time; composition lets you swap it at runtime (Strategy pattern).
  Use inheritance only for a true, stable **is-a**; otherwise compose.
- Put multiplicity on lines in your diagram — interviewers notice.

### Common examples

| Pair | Relationship | Level |
|---|---|---|
| Car — Engine | Composition | Object |
| Library — Book | Aggregation | Object |
| Department — Professor | Aggregation | Object |
| Order — OrderItem | Composition | Object |
| Doctor — Patient | Association | Object |
| ParkingLot — ParkingFloor | Composition | Object |
| Driver — Car (`drive(car)`) | Dependency | Object |
| Dog — Animal | Inheritance | Class |
| CreditCardPayment — PaymentMethod | Realization | Class |
