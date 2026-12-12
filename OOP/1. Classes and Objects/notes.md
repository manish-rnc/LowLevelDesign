# Classes and Objects

The starting point of OOP. A **class** describes a kind of thing; an **object** is one
real thing made from it.

---

## 1. Class vs Object

```
              class BankAccount            ← blueprint (written once)
          ┌───────────────────────────┐
          │ data:     owner, balance  │
          │ behaviour: deposit()      │
          └─────────────┬─────────────┘
              ┌─────────┴─────────┐
              ▼                   ▼
     BankAccount("Asha", 100)   BankAccount("Ravi", 500)   ← objects (made at runtime)
     owner="Asha"               owner="Ravi"
     balance=100                balance=500
```

| | Class | Object |
|---|---|---|
| What it is | Blueprint / type | One instance built from the blueprint |
| How many | One definition | As many as you create |
| Holds | The *shape*: which attributes and methods exist | The *values*: its own copy of the data |
| Example | `BankAccount` | `acc = BankAccount("Asha", 100)` |

Every object has three things:

- **State**: its attribute values (`balance = 100`).
- **Behaviour**: its methods (`deposit()`).
- **Identity**: which object it is, even if another has the same values (`id(acc)`).

---

## 2. Anatomy of a class

```python
class BankAccount:
    bank_name = "SBI"                              # class attribute: shared by all accounts

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner                         # instance attributes: one copy per object
        self.balance = balance

    def deposit(self, amount: float) -> None:      # instance method
        self.balance += amount

acc = BankAccount("Asha", 100)
acc.deposit(50)
print(acc.balance)   # 150
```

- **`__init__` is the initialiser, not the constructor.** `__new__` creates the empty object;
  `__init__` then fills in its attributes. You almost never write `__new__` (Singleton is the
  usual exception).
- **`self` is the object itself.** Python passes it for you:
  `acc.deposit(50)` is really `BankAccount.deposit(acc, 50)`.
- **Attributes are created by assigning to `self.x`**, usually in `__init__`. There is no separate
  field declaration (unless you use `@dataclass`, see `7. Modern Python Toolkit`).

---

## 3. Instance vs class attributes

| | Instance attribute | Class attribute |
|---|---|---|
| Defined | `self.x = ...` inside a method | Directly in the class body |
| Copies | One per object | One, shared by every object |
| Use for | Data that differs per object (`owner`, `balance`) | Constants and shared settings (`bank_name`, `MAX_LIMIT`) |

**Lookup order:** Python looks on the object first, then on the class.

```python
x, y = BankAccount("A"), BankAccount("B")

BankAccount.bank_name = "HDFC"
print(x.bank_name, y.bank_name)    # HDFC HDFC      ← both see the class value

x.bank_name = "ICICI"              # creates a NEW instance attribute on x only
print(x.bank_name, y.bank_name)    # ICICI HDFC     ← x's own copy hides the class one
```

### Pitfall: mutable class attribute

```python
class Team:
    members = []                   # BUG: one list shared by every Team

    def add(self, name: str) -> None:
        self.members.append(name)  # mutates the shared list, doesn't create a new one

a, b = Team(), Team()
a.add("Ravi")
print(b.members)                   # ['Ravi']  ← b got a's member
```

Fix: per-object data goes in `__init__`: `self.members = []`.

---

## 4. Three kinds of methods (preview)

| | Instance method | `@classmethod` | `@staticmethod` |
|---|---|---|---|
| First parameter | `self` (the object) | `cls` (the class) | none |
| Can use | Object and class data | Class data only | Only its arguments |
| Typical use | Normal behaviour (`deposit`) | Alternative constructor (`from_dict`) | Helper that belongs with the class (`is_valid_ifsc`) |

Details in `7. Modern Python Toolkit`.

---

## 5. Variables are references

A variable is a **name pointing at an object**, not a box holding a copy.

```python
a = BankAccount("Asha", 100)
b = a                    # second name for the SAME object
b.deposit(50)
print(a.balance)         # 150  ← changed through b

c = BankAccount("Asha", 150)
print(a is b)            # True   same object
print(a is c)            # False  different objects
print(a == c)            # False  same values, but default == compares identity
```

```
 a ──┐
     ├──► BankAccount(owner="Asha", balance=150)
 b ──┘
 c ─────► BankAccount(owner="Asha", balance=150)
```

- **`is`** → same object (identity).
- **`==`** → equal values, *only if* the class defines `__eq__` (or uses `@dataclass`).
  Otherwise it falls back to identity.

---

## 6. Pitfall: mutable default argument

```python
class Cart:
    def __init__(self, items=[]):      # BUG: this one list is made once, when `def` runs
        self.items = items

c1, c2 = Cart(), Cart()
c1.items.append("pen")
print(c2.items)                        # ['pen']  ← every Cart shares the same default list
```

Fix:

```python
class Cart:
    def __init__(self, items: list[str] | None = None):
        self.items = items if items is not None else []
```

A favourite interview trap. Same root cause as section 3: one shared mutable object.

---

## 7. From problem statement to classes

The first step of every LLD problem:

- **Nouns → classes** (or attributes, if they're just a value).
- **Verbs → methods.**

> "A **customer** **places** an **order** containing **items**. Each item has a **price**."

| Word | Becomes |
|---|---|
| customer, order, item | classes `Customer`, `Order`, `Item` |
| price | attribute `Item.price` (just a value, not its own class) |
| places | method `Customer.place_order()` |
| containing | relationship: `Order` has `Item`s (see `6. Class Relationships`) |

---

## 8. Interview cheat sheet

- Class = blueprint, object = instance. Object = **state + behaviour + identity**.
- `__new__` creates, `__init__` initialises. `self` is explicit in Python.
- Class attributes are shared; instance attributes are per object.
  Never keep per-object data in a mutable class attribute.
- Never use a mutable default argument (`[]`, `{}`): use `None` and create inside.
- `is` = same object; `==` = equal values only if `__eq__` is defined.
- Always add `__repr__` (or use `@dataclass`) so objects print usefully.
- Nouns → classes, verbs → methods.
