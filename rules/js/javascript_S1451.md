# Track lack of copyright and license headers

**Key:** `javascript:S1451`
**Type:** CODE_SMELL
**Severity:** BLOCKER
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** LAWFUL (RESPONSIBLE)

## Impacts

- **MAINTAINABILITY**: BLOCKER

**Tags:** `convention`

## Root Cause

Each source file should start with a header stating file ownership and the license which must be used to distribute the application.

This rule must be fed with the header text that is expected at the beginning of every file.

### Compliant solution

```

/*
 * SonarQube, open source software quality management tool.
 * Copyright (C) 2008-2013 SonarSource
 * mailto:contact AT sonarsource DOT com
 *
 * SonarQube is free software; you can redistribute it and/or
 * modify it under the terms of the GNU Lesser General Public
 * License as published by the Free Software Foundation; either
 * version 3 of the License, or (at your option) any later version.
 *
 * SonarQube is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
 * Lesser General Public License for more details.
 *
 * You should have received a copy of the GNU Lesser General Public License
 * along with this program; if not, write to the Free Software Foundation,
 * Inc., 51 Franklin Street, Fifth Floor, Boston, MA  02110-1301, USA.
 */

```

## Parameters

### `isRegularExpression`
Whether the headerFormat is a regular expression
- **Type:** BOOLEAN
- **Default:** `false`

### `headerFormat`
Expected copyright and license header
- **Type:** TEXT
