First learn Interview approach, method for any LLD problem and coding structure also 
-------------------

INTERVIEW FORMATS ( preparing for both ) :
1) Discussion LLD ( 45-60 min ) : whiteboard / doc, class diagram, core code, follow-up questions
   - Requirements ( 5 min ) : clarifying questions, write what is in and out of scope
   - Entities + relationships ( 10 min ) : rough class diagram
   - Core code ( 20-25 min ) : interfaces first, then the main flow; skip the trivial parts
   - Follow-ups ( 5-10 min ) : "how would you add X?" -> X should be a new class, not edits to old ones ( OCP )
                               "what if two users do this at once?" -> concurrency
2) Machine coding ( 90-120 min ) : working, runnable code with a demo main
   - Requirements + design ( 15-20 min ), then code, keep 10 min at the end to run the demo and fix
   - Get a working core first, then add features one by one; running code beats a half-done perfect design

SOLVING METHOD ( any problem ) :
1. Requirements : ask, list functional ones, mark what is out of scope
2. Entities : nouns -> classes, verbs -> methods
3. Relationships : has-a / is-a, multiplicity
4. What will change -> put it behind an interface ( this is where patterns come in )
5. Code : models -> interfaces -> services -> demo
6. Edge cases, then concurrency if shared state

CODING STRUCTURE ( machine coding ) :
models/ ( entities, enums ), strategies/ or interfaces, services/ ( the logic ), main.py ( demo )

HABITS :
- Think out loud, give the reason for every choice ( "Strategy here because fee rules will change" )
- Timed practice from problem 3-4 onwards, not only at the end
- Re-solve old problems from scratch a week later 
