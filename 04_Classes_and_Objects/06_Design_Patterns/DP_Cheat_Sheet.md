# Python Design Patterns — Elaborated Cheat Sheet

### 1. Factory Pattern (Creational)
* **Cheat-Sheet Rule:** Pass an input $\rightarrow$ get back a newly created object.
* **The Problem It Solves:** Scattering `if/elif/else` blocks across your main code every time you need to decide which class to instantiate. If you add a new class later, you would have to hunt down and edit every `if/else` block in your program.
* **How It Works Under the Hood:** You centralize object creation inside one function or static method. Your main code passes a simple identifier (a string, boolean, or number), and the factory calls `ClassName()` and returns the live instance.
* **When to Reach for It:** When your code won't know *which* specific class it needs until the program is actually running (for example, reacting to a user's dropdown choice or a config setting).

---

### 2. Builder Pattern (Creational)
* **Cheat-Sheet Rule:** Chain `.set_x()` methods returning `self` $\rightarrow$ call `.build()` at the end.
* **The Problem It Solves:** "Telescoping constructors"—calling `__init__` with 8 or 10 positional arguments (`Pizza("Large", "Thin", True, False, True, None)`), where it is impossible to tell what each `True` or `False` means without reading the class source code.
* **How It Works Under the Hood:** A helper `Builder` class holds the object while it is still under construction. Every setter method updates one attribute and executes `return self` (handing back the builder itself), which allows you to chain method calls with dots until `.build()` returns the finished object.
* **When to Reach for It:** When creating an object requires several optional steps or customizations, and you want the setup code to read like plain English.

---

### 3. Singleton Pattern (Creational)
* **Cheat-Sheet Rule:** Gatekeep `__new__` so only one object exists in memory.
* **The Problem It Solves:** Different parts of your program accidentally creating multiple independent copies of a resource that must be shared—such as an app configuration state, a hardware controller, or a single database connection pool.
* **How It Works Under the Hood:** Before Python runs `__init__` to set attributes, it runs `__new__` to allocate memory for the blank object. By checking a class-level `_instance` variable inside `__new__`, you only call `super().__new__(cls)` the very first time; every later call returns that exact same memory reference.
* **When to Reach for It:** When having two instances of a class at the same time would cause conflicts, wasted memory, or out-of-sync state.

---

### 4. Adapter Pattern (Structural)
* **Cheat-Sheet Rule:** Wrap an incompatible object to translate its method name.
* **The Problem It Solves:** You have a class you cannot edit (like a third-party library or legacy module) whose method names or return formats do not match what your application expects.
* **How It Works Under the Hood:** You write a small wrapper class that accepts the incompatible object in `__init__`. On the outside, the adapter exposes the exact method name your app calls; on the inside, it delegates the work to the wrapped object's real method and converts the result if needed.
* **When to Reach for It:** When connecting two pieces of working code that speak different "languages" without rewriting either side.

---

### 5. Decorator Pattern (Structural)
* **Cheat-Sheet Rule:** Wrap an object inside layers with the same method name to stack extra behavior.
* **The Problem It Solves:** Subclass explosion—having to create dozens of rigid combinations like `LoudMessage`, `EncryptedMessage`, `LoudEncryptedMessage`, and `TimestampedLoudEncryptedMessage`.
* **How It Works Under the Hood:** Both the base object and every decorator wrapper share the exact same method signature (like `.send()`). Because they share the same interface, you can nest one wrapper inside another like Russian dolls, and each layer adds its own behavior before or after calling the inner object's `.send()`.
* **When to Reach for It:** When you want to mix, match, and stack optional add-on features dynamically at runtime.

---

### 6. Strategy Pattern (Behavioral)
* **Cheat-Sheet Rule:** Plug a live behavior object into a main class and swap it whenever needed.
* **The Problem It Solves:** Hardcoding multiple variations of an algorithm (like shipping rates, sorting rules, or travel modes) inside one giant method with `if/elif/else` statements.
* **How It Works Under the Hood:** Each algorithm is isolated in its own small class with a standardized method name (like `.get_eta()`). Your main class stores an active strategy object in an attribute (`self.strategy`) and delegates the work to it—meaning you can replace `self.strategy` with