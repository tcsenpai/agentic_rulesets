# Allowing requests with excessive content length is security-sensitive

**Key:** `typescript:S5693`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `cwe`, `express.js`

## Assess The Problem

## Ask Yourself Whether

- 
size limits are not defined for the different resources of the web application.

- 
the web application is not protected by [rate limiting](https://en.wikipedia.org/wiki/Rate_limiting) features.

- 
the web application infrastructure has limited resources.

There is a risk if you answered yes to any of those questions.

## Root Cause

Rejecting requests with significant content length is a good practice to control the network traffic intensity and thus resource consumption in
order to prevent DoS attacks.

## How To Fix

## Recommended Secure Coding Practices

- 
For most of the features of an application, it is recommended to limit the size of requests to:

  - 
lower or equal to 8mb for file uploads.

  - 
lower or equal to 2mb for other requests.

It is recommended to customize the rule with the limit values that correspond to the web application.

## Sensitive Code Example

[formidable](https://www.npmjs.com/package/formidable) file upload module:

```

const form = new Formidable();
form.maxFileSize = 10000000; // Sensitive: 10MB is more than the recommended limit of 8MB

const formDefault = new Formidable(); // Sensitive, the default value is 200MB

```

[multer](https://www.npmjs.com/package/multer) (Express.js middleware) file upload module:

```

let diskUpload = multer({
  storage: diskStorage,
  limits: {
    fileSize: 10000000; // Sensitive: 10MB is more than the recommended limit of 8MB
  }
});

let diskUploadUnlimited = multer({ // Sensitive: the default value is no limit
  storage: diskStorage,
});

```

[body-parser](https://www.npmjs.com/package/body-parser) module:

```

// 4MB is more than the recommended limit of 2MB for non-file-upload requests
let jsonParser = bodyParser.json({ limit: "4mb" }); // Sensitive
let urlencodedParser = bodyParser.urlencoded({ extended: false, limit: "4mb" }); // Sensitive

```

## Compliant Solution

[formidable](https://www.npmjs.com/package/formidable) file upload module:

```

const form = new Formidable();
form.maxFileSize = 8000000; // Compliant: 8MB

```

[multer](https://www.npmjs.com/package/multer) (Express.js middleware) file upload module:

```

let diskUpload = multer({
  storage: diskStorage,
  limits: {
     fileSize: 8000000 // Compliant: 8MB
  }
});

```

[body-parser](https://www.npmjs.com/package/body-parser) module:

```

let jsonParser = bodyParser.json(); // Compliant, when the limit is not defined, the default value is set to 100kb
let urlencodedParser = bodyParser.urlencoded({ extended: false, limit: "2mb" }); // Compliant

```

## See

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
[Owasp Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html) - Owasp Denial of Service Cheat
Sheet

- 
OWASP - [Top 10 2017 Category A6 - Security Misconfiguration](https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration)

- 
CWE - [CWE-770 - Allocation of Resources Without Limits or Throttling](https://cwe.mitre.org/data/definitions/770)

- 
CWE - [CWE-400 - Uncontrolled Resource Consumption](https://cwe.mitre.org/data/definitions/400)

## Parameters

### `fileUploadSizeLimit`
The maximum size of HTTP requests handling file uploads (in bytes)
- **Type:** INTEGER
- **Default:** `8000000`

### `standardSizeLimit`
The maximum size of regular HTTP requests (in bytes)
- **Type:** INTEGER
- **Default:** `2000000`
