# Media elements should have captions

**Key:** `javascript:S4084`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: LOW

**Tags:** `accessibility`, `react`

## How To Fix

If captions are missing from your media elements, you can fix this by adding a `<track>` element with the
`kind="captions"` attribute inside your `<audio>` or `<video>` element. However, for video elements that
have the `muted` attribute, captions are not required.

#### Noncompliant code example

```

<audio {...props} />; // Noncompliant
<video {...props} />; // Noncompliant

```

#### Compliant solution

```

<audio><track kind="captions" {...props} /></audio>
<video><track kind="captions" {...props} /></video>
<video muted {...props} ></video>

```

## Root Cause

Captions in HTML media elements are text versions of the audio content, synchronized with the video. They are essential for individuals who are
deaf or hard of hearing, as they provide a text alternative for the audio information. They can also be beneficial for individuals who are not native
speakers of the language of the video, or for situations where the audio cannot be heard.

In the context of accessibility, providing captions for media elements is a requirement under the Web Content Accessibility Guidelines (WCAG).
Without captions, you are excluding a portion of your audience who rely on them to understand the content of your media.

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [media-has-caption](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/media-has-caption.md)

- 
MDN web docs - [audio element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/audio)

- 
MDN web docs - [video element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/video)

- 
MDN web docs - [track element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/track)

- 
WCAG - [Captions](https://www.w3.org/WAI/WCAG21/Understanding/captions-prerecorded.html)

- 
WCAG - [Audio Description or Media
Alternative](https://www.w3.org/WAI/WCAG21/Understanding/audio-description-or-media-alternative-prerecorded.html)
