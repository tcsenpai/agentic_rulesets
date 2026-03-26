# "<object>" tags should provide an alternative content

**Key:** `typescript:S5264`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `accessibility`, `react`, `wcag2-a`

## Resources

- 
[WCAG2, H53](https://www.w3.org/TR/WCAG20-TECHS/H53.html) - Using the body of the object element

- 
[WCAG2, 1.1.1](https://www.w3.org/WAI/WCAG21/quickref/?versions=2.0#qr-text-equiv-all) - Non-text Content

- 
[WCAG2, 1.2.3](https://www.w3.org/WAI/WCAG21/quickref/?versions=2.0#qr-media-equiv-audio-desc) - Audio Description or Media Alternative
(Prerecorded)

- 
[WCAG2, 1.2.8](https://www.w3.org/WAI/WCAG21/quickref/?versions=2.0#qr-media-equiv-text-doc) - Media Alternative (Prerecorded)

### Related rules

- 
Web:ImgWithoutAltCheck

## Root Cause

The `<object>` HTML element represents an external resource, which can be treated as an image, a nested browsing context, or a
resource to be handled by a plugin. The element’s children are the fallback content. This allows multiple object elements to be nested inside
each other, targeting multiple user agents with different capabilities, with the user agent picking the first one it supports.

Assistive technologies, such as screen readers, will not be able to render `<object>` elements, in such cases it is the content of
the `<object>` which is provided to the user. This alternative content needs to be accessible or the screen readers won’t be
able to use it. For example, if an `<img>` is used it must contain an `alt` attribute.

This rule raises an issue when an `<object>` tag does not have any alternative content.

```

<object></object> <!-- Noncompliant -->

<object>
  <object></object> <!-- Noncompliant -->
</object>

```

Provide alternative content to `<object>` elements.

```

<object>This application shows the simulation of two particles colliding</object>

<object>
  <img src="flower.png" alt="Flower growing in a pot" />
</object>

<object>
  <object>
    This application shows the simulation of two particles colliding
  </object>
</object>

```
