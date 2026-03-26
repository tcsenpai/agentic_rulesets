# Modern Blob methods should be used instead of FileReader

**Key:** `javascript:S7756`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `javascript`, `modernization`, `promise`

## Introduction

This is an issue when using `FileReader#readAsArrayBuffer()` or `FileReader#readAsText()` without additional parameters, as
these can be replaced with simpler Promise-based alternatives.

## Root Cause

The `FileReader` API was designed before promises became standard in JavaScript. It requires verbose callback-based code with event
listeners for 'load' and 'error' events.

The newer `Blob#arrayBuffer()` and `Blob#text()` methods return promises directly, making the code much cleaner and easier to
understand. They eliminate the need for:

- 
Creating FileReader instances

- 
Setting up event listeners

- 
Wrapping everything in Promise constructors

- 
Handling both success and error callbacks

This modernization improves code readability and reduces the chance of errors in promise handling. The newer methods are well-supported in modern
browsers and provide the same functionality with less boilerplate code.

### What is the potential impact?

Using outdated FileReader patterns makes code unnecessarily complex and harder to maintain. The verbose callback-based approach increases the
likelihood of errors in promise handling and makes the codebase less consistent with modern JavaScript practices.

### How to fix?

Replace FileReader#readAsArrayBuffer() with the simpler Blob#arrayBuffer() method that returns a promise directly.

#### Non-compliant code example

```

const arrayBuffer = await new Promise((resolve, reject) => {
  const fileReader = new FileReader();
  fileReader.addEventListener('load', () => {
    resolve(fileReader.result);
  });
  fileReader.addEventListener('error', () => {
    reject(fileReader.error);
  });
  fileReader.readAsArrayBuffer(blob); // Noncompliant
});

```

#### Compliant code example

```

const arrayBuffer = await blob.arrayBuffer();

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [prefer-blob-reading-methods](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/prefer-blob-reading-methods.md)

- 
Blob.arrayBuffer() - MDN - [Documentation for the modern Blob.arrayBuffer()
method](https://developer.mozilla.org/en-US/docs/Web/API/Blob/arrayBuffer)

- 
Blob.text() - MDN - [Documentation for the modern Blob.text() method](https://developer.mozilla.org/en-US/docs/Web/API/Blob/text)

- 
FileReader - MDN - [Documentation for the legacy FileReader API](https://developer.mozilla.org/en-US/docs/Web/API/FileReader)
