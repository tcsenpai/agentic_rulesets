# Label elements should have a text label and an associated control

**Key:** `javascript:S6853`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `accessibility`, `react`

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [label-has-associated-control](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/label-has-associated-control.md)

- 
MDN web docs - [The Label element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/label)

- 
W3C - [Info and Relationships](https://www.w3.org/WAI/WCAG21/Understanding/info-and-relationships)

- 
W3C - [Labels or Instructions](https://www.w3.org/WAI/WCAG21/Understanding/labels-or-instructions)
# end::resources[]

## How To Fix

If you have a pair of control and `<label>` elements, make sure that the `<label>` wraps the control element.
If you lack a control element, add one.

It is strongly recommended to avoid using generated `id`s since they must be deterministic.

#### Noncompliant code example

```

<input type="text" />
<label>Favorite food</label>

```

#### Compliant solution

```

<label>
  <input type="text" />
  Favorite food
</label>

```

#### Noncompliant code example

```

<label>Favorite food</label>

```

#### Compliant solution

```

<label>
  <MyCustomInput />
  Favorite food
</label>

```

## Root Cause

When a label element lacks a text label or an associated control, it can lead to several issues:

1. 
**Poor Accessibility**: Screen readers rely on correctly associated labels to describe the function of the form control. If the label is
not properly associated with a control, it can make the form difficult or impossible for visually impaired users to understand or interact with.

2. 
**Confusing User Interface**: Labels provide users with clear instructions about what information is required in a form control. Without
a properly associated label, users might not understand what input is expected, leading to confusion and potential misuse of the form.

3. 
**Code Maintainability**: Properly structured and labeled code is easier to read, understand, and maintain. When labels are not correctly
associated, it can make the code more difficult to navigate and debug, especially for new developers or those unfamiliar with the codebase.

Control elements are:
* `<input>`
* `<meter>`
* `<output>`
* `<progress>`
* `<select>`
* `<textarea>`

### Exceptions

Custom components may contain control elements, therefore label elements containing custom elements do not raise issues.

## Introduction

A `<label>` element should wrap a control element or have an `<htmlFor>` attribute referencing a control and text
content.
