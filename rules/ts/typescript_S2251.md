# A "for" loop update clause should move the counter in the right direction

**Key:** `typescript:S2251`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

## Root Cause

In a `for` loop, the update clause is responsible for modifying the loop counter variable in the appropriate direction to control the
loop’s iteration. It determines how the loop counter variable changes with each iteration of the loop. The loop counter should move in the right
direction to prevent infinite loops or unexpected behavior.

This rule raises an issue when the loop counter is updated in the wrong direction with respect to the loop termination condition.

```

for (let i = 0; i < strings.length; i--) { // Noncompliant: The counter 'i' is decremented, making the loop infinite
  //...
}

```

To ensure the `for` loop behaves as expected, you should specify the correct update clause that moves the loop counter in the right
direction based on the loop’s logic and desired outcome.

```

for (let i = 0; i < strings.length; i++) {
  //...
}

```

## Resources

### Documentation

- 
MDN web docs - [`for`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for)

- 
Wikipedia - [Infinite loop](https://en.wikipedia.org/wiki/Infinite_loop)
