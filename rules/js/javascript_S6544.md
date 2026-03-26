# Promises should not be misused

**Key:** `javascript:S6544`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `async`, `es2017`, `promise`, `type-dependent`

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-misused-promises](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-misused-promises.mdx)

- 
[eslint](https://eslint.org) - Rule [no-async-promise-executor](https://eslint.org/docs/latest/rules/no-async-promise-executor)

- 
MDN web docs - [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)

- 
MDN web docs - [Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)

- 
MDN web docs - [Async function](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function)

- 
MDN web docs - [IIFE](https://developer.mozilla.org/en-US/docs/Glossary/IIFE)

## Root Cause

Promises need to be resolved or awaited to return the expected value, otherwise, they return the promise object.

**Unresolved promises:**

Forgetting to await a promise is a frequent mistake. There are places where the use of a promise object is confusing or unclear because the
developer forgot to resolve it.

This rule forbids returning promises where another type is expected such as in:

- 
conditionals

- 
void returns

- 
spread operators

### What is the potential impact?

Using a promise instead of its resolved value can have unexpected results leading to bugs.

- 
In conditionals, it will always return a truthy value.

- 
In places where the expected type is void, returning a promise is often a mistake.

- 
Using the spread operator on a promise will raise an exception.

The executor function of a promise can also be an async function. However, this usually denotes a mistake:

- 
If an async executor function throws an error, the error won’t cause the created promise to reject and will be lost. Therefore, this could make
it difficult to debug and handle runtime errors.

- 
If a promise executor function is using `await`, this means that it’s not necessary to use the `Promise` constructor, or
the scope of the Promise constructor can be reduced.

### Exceptions

This rule can be ignored for promises that you know will always resolve like timers.

```

await new Promise(resolve => time.setTimeout(1000));

```

This rule does not flag conditionals that check whether a Promise-typed variable has been initialized when the same variable is assigned within the
conditional body. This is a common lazy initialization pattern.

```

let cachedData;
function getData() {
  if (!cachedData) {
    cachedData = fetchData();
  }
  return cachedData;
}

```

## How To Fix

If you mistakenly treated a promise as its resolved value, you can ensure it is properly resolved by using await or resolve on the promise. In some
cases, you may need to use an "immediately invoked function expression" (IIFE):

```

(async function foo() {
  const result = await bar();
  // work with result
})();

```

#### Noncompliant code example

```

const promise = new Promise((resolve, reject) => {
  // ...
  resolve(false)
});
if (promise) {
  // ...
}

```

#### Compliant solution

```

const promise = new Promise((resolve, reject) => {
  // ...
  resolve(false)
});
if (await promise) {
  // ...
}

```

#### Noncompliant code example

```

const p = new Promise(async (resolve, reject) => {
  doSomething('Hey, there!', function(error, result) {
    if (error) {
      reject(error);
      return;
    }
    await saveResult(result)
    resolve(result);
  });
});

await p;

```

#### Compliant solution

```

const p = new Promise((resolve, reject) => {
  doSomething('Hey, there!', function(error, result) {
    if (error) {
      reject(error);
      return;
    }
    resolve(result);
  });
});

const result = await p;
await saveResult(result);

```

#### Noncompliant code example

```

apiCalls.forEach(async (apiCall) => {
  await apiCall.send();
});

```

#### Compliant solution

```

for (const apiCall of apiCalls) {
  await apiCall.send();
}

```

### How does this work?

In JavaScript, a promise is a mechanism to perform tasks asynchronously.
To this end, the language provides the `Promise` object which represents the eventual completion or
failure of an asynchronous operation and its resulting value.
A promise can be created with the `Promise` constructor accepting an executor function as an argument,
which has `resolve` and `reject` parameters that are invoked when the promise completes or fails.

The logic of the promise is executed when it is called, however, its result is obtained only when the promise is resolved or awaited.
