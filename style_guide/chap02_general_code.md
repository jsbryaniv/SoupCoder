
# Code Style Guide — General Code Style

## Clarity above all

Clarity is the highest priority in code.

It is almost always better to write out steps explicitly rather than compress logic into a single clever line.
Avoid dense expressions, nested logic, or implicit transformations that obscure intent.

Prefer:
- Step-by-step transformations
- Intermediate variables with clear names
- Explicit control flow

Code should be understandable on first read without mental unpacking.

## Logical grouping and spacing

Code should be organized into clear, logical blocks.
- Group related operations together
- Separate unrelated blocks with whitespace
- Each block should represent a single conceptual step

A reader should be able to scan the file and immediately identify:
- Where one step ends
- Where the next begins

Avoid long, uninterrupted blocks of code.

## Naming conventions

Use consistent and descriptive naming.
Names involving multiple words should go from left to right largest scope to smallest (e.g. `data_train, data_test` rather than `train_data, test_data`), as this improves readability when scanning vertically.
When possible, use consistent naming lengths to improve visual alignment:
```
t_start = ...
t_final = ...

x_load  = ...
x_save  = ...
```

We use the following capitalization conventions:
- Variables: lowercase snake_case
   - Short names are acceptable for simple or local variables
   - Uppercase may be used for standard mathematical symbols (e.g. X, T)
- Functions: lowercase snake_case
   - Names should describe the transformation being performed
- Classes: CamelCase
   - Names should represent entities or structured data

Avoid:
- Abbreviations unless they are standard
- Single-letter names outside of well-understood contexts

## Indentation and alignment

Indentation is used to reinforce structure and improve readability.
- Align related lines when it improves clarity
- Keep indentation visually consistent across similar constructs
- Use parentheses to break long lines across multiple lines

Example:
```
result = (
    process_data(data, config)
    + adjust_offset(offset)
    - correction_term
)
```


## Comments

Comments are required to explain structure and intent.

### Block comments

Every logical block of code should have a comment above it, even if the operation is simple.
```
# Normalize vector
v = v / np.linalg.norm(v)
```
The goal is to make the structure of the code immediately clear when scanning.

### Inline comments

Use inline comments sparingly.
- Only when additional clarification is needed
- Do not restate obvious operations

### Multi-step block comments

When a block contains multiple steps, annotate each step explicitly using hyphen-style comments.
```
# Normalize vector
# - Compute magnitude
mag = np.linalg.norm(v)
# - Divide each element by magnitude
v = v / mag
```
This makes multi-step logic easy to follow without reading line-by-line.

### Section comments

Use section comments to separate larger regions of code.  
Use sparingly, only when grouping multiple related blocks.
```
# ------------------------------------
# --- Data Processing
# ------------------------------------
```

Avoid overusing section headers, as they reduce their effectiveness.


## Summary

Code should be:
- Clear and explicit
- Visually organized
- Consistently structured

A reader should be able to understand both the structure and intent of the code by scanning it, without deep inspection.
