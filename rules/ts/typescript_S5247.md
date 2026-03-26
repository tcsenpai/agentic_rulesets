# Disabling auto-escaping in template engines is security-sensitive

**Key:** `typescript:S5247`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `cwe`, `type-dependent`

## Root Cause

To reduce the risk of cross-site scripting attacks, templating systems, such as `Twig`,  `Django`,  `Smarty`, 
`Groovy's template engine`, allow configuration of automatic variable escaping before rendering templates. When escape occurs, characters
that make sense to the browser (eg: <a>) will be transformed/replaced with escaped/sanitized values (eg: & lt;a& gt; ).

Auto-escaping is not a magic feature to annihilate all cross-site scripting attacks, it depends on [the strategy applied](https://twig.symfony.com/doc/3.x/filters/escape.html) and the context, for example a "html auto-escaping" strategy 
(which only transforms html characters into [html entities](https://developer.mozilla.org/en-US/docs/Glossary/Entity)) will not be relevant
when variables are used in a [html attribute](https://en.wikipedia.org/wiki/HTML_attribute) because '`:`' character is not
escaped and thus an attack as below is possible:

```

<a href="{{ myLink }}">link</a> // myLink = javascript:alert(document.cookie)
<a href="javascript:alert(document.cookie)">link</a> // JS injection (XSS attack)

```

## How To Fix

## Recommended Secure Coding Practices

Enable auto-escaping by default and continue to review the use of inputs in order to be sure that the chosen auto-escaping strategy is the right
one.

## Sensitive Code Example

[mustache.js](https://www.npmjs.com/package/mustache) template engine:

```

let Mustache = require("mustache");

Mustache.escape = function(text) {return text;}; // Sensitive

let rendered = Mustache.render(template, { name: inputName });

```

[handlebars.js](https://www.npmjs.com/package/handlebars) template engine:

```

const Handlebars = require('handlebars');

let source = "<p>attack {{name}}</p>";

let template = Handlebars.compile(source, { noEscape: true }); // Sensitive

```

[markdown-it](https://www.npmjs.com/package/markdown-it) markup language parser:

```

const markdownIt = require('markdown-it');
let md = markdownIt({
  html: true // Sensitive
});

let result = md.render('# <b>attack</b>');

```

[marked](https://www.npmjs.com/package/marked) markup language parser:

```

const marked = require('marked');

marked.setOptions({
  renderer: new marked.Renderer(),
  sanitize: false // Sensitive
});

console.log(marked("# test <b>attack/b>"));

```

[kramed](https://www.npmjs.com/package/kramed) markup language parser:

```

let kramed = require('kramed');

var options = {
  renderer: new kramed.Renderer({
    sanitize: false // Sensitive
  })
};

```

## Compliant Solution

[mustache.js](https://www.npmjs.com/package/mustache) template engine:

```

let Mustache = require("mustache");

let rendered = Mustache.render(template, { name: inputName }); // Compliant autoescaping is on by default

```

[handlebars.js](https://www.npmjs.com/package/handlebars) template engine:

```

const Handlebars = require('handlebars');

let source = "<p>attack {{name}}</p>";
let data = { "name": "<b>Alan</b>" };

let template = Handlebars.compile(source); // Compliant by default noEscape is set to false

```

[markdown-it](https://www.npmjs.com/package/markdown-it) markup language parser:

```

let md = require('markdown-it')(); // Compliant by default html is set to false

let result = md.render('# <b>attack</b>');

```

[marked](https://www.npmjs.com/package/marked) markup language parser:

```

const marked = require('marked');

marked.setOptions({
  renderer: new marked.Renderer()
}); // Compliant by default sanitize is set to true

console.log(marked("# test <b>attack/b>"));

```

[kramed](https://www.npmjs.com/package/kramed) markup language parser:

```

let kramed = require('kramed');

let options = {
  renderer: new kramed.Renderer({
    sanitize: true // Compliant
  })
};

console.log(kramed('Attack [xss?](javascript:alert("xss")).', options));

```

## See

- 
OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

- 
[OWASP Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md) - XSS
Prevention Cheat Sheet

- 
OWASP - [Top 10 2017 Category A7 - Cross-Site Scripting
(XSS)](https://owasp.org/www-project-top-ten/2017/A7_2017-Cross-Site_Scripting_(XSS))

- 
CWE - [CWE-79 - Improper Neutralization of Input During Web Page Generation ('Cross-site
Scripting')](https://cwe.mitre.org/data/definitions/79)

## Assess The Problem

## Ask Yourself Whether

- 
Templates are used to render web content and

  - 
dynamic variables in templates come from untrusted locations or are user-controlled inputs

  - 
there is no local mechanism in place to sanitize or validate the inputs.

There is a risk if you answered yes to any of those questions.
