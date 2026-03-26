# Attributes should not be accessed on "None" values

**Key:** `pythonbugs:S2259`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonbugs

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `cwe`

## How To Fix

If your code contains `if-else` statements or similar constructs where some branches potentially assign the `None` value to a
variable, you must ensure that this variable is handled safely afterwards. I.e., its attributes should not be accessed at all or only after explicitly
confirming that it is not `None`.

Similarly, for any function calls that can return `None` under certain conditions, carefully confirm that your code avoids these
conditions. Again, the safest approach is to check for a `None` return value explicitly.

#### Noncompliant code example

```

def render(file_path):
    if os.path.isfile(file_path):
        data = interpret_csv(file_path)
    else:
        data = None

    # ...

    data.plot_graph() # Noncompliant

```

#### Compliant solution

```

def render(file_path):
    if os.path.isfile(file_path):
        data = interpret_csv(file_path)
    else:
        data = None

    # ...

    if data is not None:
        data.plot_graph()
    else:
        print("No data available.")

```

### How does this work?

In the given example, the function `render` tries to load information into a variable `data`, depending on whether
`file_path` is a path to a file. If this is not the case, `None` is assigned to `data`.

At the end of the function, a method `plot_graph()` is called on `data`. The call is sure to fail if `data` was
assigned to `None`. This is prevented by checking first whether `data` is not `None` before performing the call.

## Introduction

Accessing attributes on `None` is almost always a logical error and will raise an `AttributeError`. To fix this issue, make
sure not to access an attribute or method on a value that can be `None`.

## Resources

### Documentation

  -  The Python Data Model on [None](https://docs.python.org/3/reference/datamodel.html#none) 

  -  [Attribute Error](https://docs.python.org/3/library/exceptions.html#AttributeError) 

  -  [Attribute References](https://docs.python.org/3/reference/expressions.html#attribute-references) 

### Articles & blog posts

  -  CVE - [CWE-476 - NULL Pointer Dereference](https://cwe.mitre.org/data/definitions/476)

## Root Cause

`None` is a built-in object that represents the absence of a value. It is often used as a placeholder value for variables that only
sometimes hold a value or as a return value for method calls that have no result.

Attributes and methods of symbols that sometimes can be `None` should only be accessed in circumstances where it is certain that they
are not set to `None`. Otherwise, an `AttributeError` is raised, and the program is interrupted. Hence, this issue indicates a
logical error as it results from incorrect assumptions about the state of variables or the results of computations.

### What is the potential impact?

Issues of this type interrupt the normal execution of a program, causing it to crash or putting it into an inconsistent state. Therefore, this
issue might impact the availability and reliability of your application, or even result in data loss.

If a `None` value can be induced by user input, this issue may even be exploited by attackers to disrupt your application or gain
information from stack traces.

### Exceptions

`None` does support a fixed set of special attributes like `__class__` or `__bool__`, and this issue is not raised
when accessing these attributes.
