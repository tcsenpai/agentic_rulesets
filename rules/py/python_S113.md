# Files should end with a newline

**Key:** `python:S113`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `convention`

## Root Cause

Some tools such as Git work better when files end with an empty line. This rule simply generates an issue if it is missing.

For example, a Git diff looks like this if the empty line is missing at the end of the file:

```

+class Test:
+    pass
 \ No newline at end of file

```
