# UML (Unified Modelling Language) 

1. Structural Diagrams ( 7 types ) : need to learn one that is class diagram, this is sufficient for most of the cases 

2. Behavioral Diagrams ( 7 types ) : not much asked but can learn one of them that is sequence diagram 

___________________________________________________

Representation of access modifiers : 
private    - 
protected  # 
public     + 

<< >> to represent abstract class 

Example :

```
+-----------------------------+
|        <<abstract>>         |
|           Vehicle           |   <- class name
+-----------------------------+
| - number_plate : str        |   <- attributes  ( private   : only Vehicle can use it )
| # speed : int               |                  ( protected : Vehicle and its subclasses )
| + wheels : int              |                  ( public    : anyone )
+-----------------------------+
| + start() : None            |   <- methods     ( name(params) : return type )
| # accelerate(by: int) : None|
| - log(msg: str) : None      |
+-----------------------------+
```

Same class in Python ( C++ enforces access modifiers at compile time. Python does not: `_name` is only a convention, and `__name` is renamed to `_ClassName__name` (name mangling), so it can still be accessed ) :

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):                       # <<abstract>>
    def __init__(self, number_plate: str, wheels: int):
        self.__number_plate = number_plate  # -  private   : __name
        self._speed = 0                     # #  protected : _name
        self.wheels = wheels                # +  public    : name

    @abstractmethod
    def start(self) -> None: ...          # +

    def _accelerate(self, by: int) -> None:   # #
        self._speed += by

    def __log(self, msg: str) -> None:        # -
        print(msg)
```

