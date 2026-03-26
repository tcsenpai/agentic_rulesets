# HTML "<table>" should not be used for layout purposes

**Key:** `typescript:S5257`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `accessibility`, `react`

## Resources

- 
[Document and website structure](https://developer.mozilla.org/en-US/docs/Learn/HTML/Introduction_to_HTML/Document_and_website_structure)

## Root Cause

HTML <table> elements should not be used for layout purposes as it can confuse screen readers. It is recommended to use CSS instead.

This rule raises an issue on every `<table>` element containing a `role` attribute set to `"presentation"`
or `"none"`, which is how [W3C recommends](https://www.w3.org/WAI/tutorials/tables/tips/) marks layout tables.

### Noncompliant code example

```

<table role="presentation"><!-- Noncompliant -->
<!-- ... -->
</table>

```
