
# Code Style Guide — Overview

## Introduction

This guide defines the coding standards for this repository. Its purpose is to ensure consistency, readability, and maintainability across the codebase.

It covers how code should be structured at multiple levels, including:
- Project organization
- File structure
- Function and class design
- Typing and conventions

This guide is organized into:
- **Overview** — high-level principles and philosophy  
- **Chapters** — concrete rules for specific areas (e.g. files, functions, typing)  
- **Motifs** — preferred solutions for recurring design problems  
- **Templates** — standard code scaffolds for common patterns  

The overview defines the high-level principles and goals. The chapters show how to apply those principles in practice.


## Philosophy

### Clarity is the highest priority

Code should be easy to read and understand.  
Avoid clever or overly compact solutions if they reduce readability.  
Prefer explicit, straightforward implementations.  
Be verbose about every action; you cannot be too pedantic and redundancy is good.  
Use descriptive names for variables, functions, and modules.  
Write code that is self-explanatory and easy to follow.

### Code should be visually clean
Code should not only be correct, but also visually organized and easy to scan.

- Maintain consistent spacing and alignment where it improves readability  
- Group related lines into clear logical blocks  
- Use whitespace intentionally to separate concepts  
- Avoid dense, cluttered code  

Well-formatted code reduces cognitive load and makes structure immediately apparent.

### Function-first framework

The codebase should be structured as a library of well-defined functions.

Functions should:
- Have clear inputs and outputs  
- Perform a single, well-defined task  
- Be reusable and composable  

Avoid hidden state and implicit behavior. Prefer pure or near-pure functions when possible.

### Modular design: one action, one function

Each function should do exactly one thing.  
Do not mix responsibilities (e.g. loading data and processing it).  
This improves testability, reuse, and clarity.

### Objects hold data not behavior

Objects should represent structured state with identity, not workflows.  
Use classes when data has a clear structure, maintains invariants, or benefits from a stable interface (e.g. indexing or caching).
Methods should only be used for behavior intrinsic to the object (e.g. representation, validation, container access, or domain-standard updates like `model.fit`).  
Avoid using classes to hide multi-step processing.  
Objects hold data, functions perform transformations -- avoid mixing these responsibilities.

### Clear hierarchy of modules

Modules should form a clear, directed hierarchy.  
Imports should be one-directional.  
Lower-level modules should not depend on higher-level modules.  
Cyclic dependencies are not allowed, except for annotation imports (e.g. for type hints), which may reference higher-level modules when necessary.

### Colocation of related code

Related code should be colocated in the same module or package.  
In particular tests should be colocated with the code they test, rather than in a separate test directory.  
This improves discoverability and makes it easier to maintain the relationship between code and tests.

### Use industry standards

When a standard solution exists (libraries, patterns, conventions), prefer it over custom implementations.  
Do not reinvent common functionality without a strong reason.


## Conclusion

These rules and principles are designed to create a codebase that is easy to understand, maintain, and extend.  
This ensures the codebase remains structured, predictable, and scalable.
