# SonarCloud Rules: TypeScript (ts)

Total: 536 rules

| Key | Name | Type | Severity |
|-----|------|------|----------|
| [`tsarchitecture:S7134`](tsarchitecture_S7134.md) | Architectural constraints should not be violated | CODE_SMELL | CRITICAL |
| [`tsarchitecture:S7197`](tsarchitecture_S7197.md) | Circular file imports should be resolved | CODE_SMELL | CRITICAL |
| [`tsarchitecture:S7788`](tsarchitecture_S7788.md) | Relationships should align with the intended architecture | CODE_SMELL | MAJOR |
| [`tsarchitecture:S7789`](tsarchitecture_S7789.md) | Files should be located according to the intended architecture | CODE_SMELL | MAJOR |
| [`tsarchitecture:S8134`](tsarchitecture_S8134.md) | Forbidden relationships should be removed to solve tangles as directed by the project's architect | CODE_SMELL | MAJOR |
| [`tsarchitecture:S8464`](tsarchitecture_S8464.md) | Intended architecture components should be implemented | CODE_SMELL | MAJOR |
| [`tsarchitecture:S8483`](tsarchitecture_S8483.md) | Architecture directive to rename a component should be applied | CODE_SMELL | MAJOR |
| [`tsarchitecture:S8484`](tsarchitecture_S8484.md) | Architecture directive to move a component should be applied | CODE_SMELL | MAJOR |
| [`tsarchitecture:S8487`](tsarchitecture_S8487.md) | Relationships should align with the interface design of the intended architecture | CODE_SMELL | MAJOR |
| [`tssecurity:S2076`](tssecurity_S2076.md) | OS commands should not be vulnerable to command injection attacks | VULNERABILITY | BLOCKER |
| [`tssecurity:S2078`](tssecurity_S2078.md) | LDAP queries should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`tssecurity:S2083`](tssecurity_S2083.md) | I/O function calls should not be vulnerable to path injection attacks | VULNERABILITY | BLOCKER |
| [`tssecurity:S2091`](tssecurity_S2091.md) | XPath expressions should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`tssecurity:S2631`](tssecurity_S2631.md) | Regular expressions should not be vulnerable to Denial of Service attacks | VULNERABILITY | CRITICAL |
| [`tssecurity:S3649`](tssecurity_S3649.md) | Database queries should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`tssecurity:S4684`](tssecurity_S4684.md) | Database Operations should not be vulnerable to mass assignment | VULNERABILITY | CRITICAL |
| [`tssecurity:S5131`](tssecurity_S5131.md) | Endpoints should not be vulnerable to reflected cross-site scripting (XSS) attacks | VULNERABILITY | BLOCKER |
| [`tssecurity:S5144`](tssecurity_S5144.md) | Server-side requests should not be vulnerable to forging attacks | VULNERABILITY | MAJOR |
| [`tssecurity:S5145`](tssecurity_S5145.md) | Logging should not be vulnerable to injection attacks | VULNERABILITY | MINOR |
| [`tssecurity:S5146`](tssecurity_S5146.md) | HTTP request redirections should not be open to forging attacks | VULNERABILITY | BLOCKER |
| [`tssecurity:S5147`](tssecurity_S5147.md) | NoSQL operations should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`tssecurity:S5334`](tssecurity_S5334.md) | Dynamic code execution should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`tssecurity:S5335`](tssecurity_S5335.md) | Imports should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`tssecurity:S5496`](tssecurity_S5496.md) | Server-side templates should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`tssecurity:S5696`](tssecurity_S5696.md) | DOM updates should not lead to cross-site scripting (XSS) attacks | VULNERABILITY | BLOCKER |
| [`tssecurity:S5883`](tssecurity_S5883.md) | OS commands should not be vulnerable to argument injection attacks | VULNERABILITY | MINOR |
| [`tssecurity:S6096`](tssecurity_S6096.md) | Extracting archives should not lead to zip slip vulnerabilities | VULNERABILITY | BLOCKER |
| [`tssecurity:S6105`](tssecurity_S6105.md) | DOM updates should not lead to open redirect vulnerabilities | VULNERABILITY | BLOCKER |
| [`tssecurity:S6287`](tssecurity_S6287.md) | Applications should not create session cookies from untrusted input | VULNERABILITY | MAJOR |
| [`tssecurity:S6350`](tssecurity_S6350.md) | System command arguments constructed from user input should be validated | VULNERABILITY | MAJOR |
| [`tssecurity:S6547`](tssecurity_S6547.md) | Environment variables should not be defined from untrusted input | VULNERABILITY | MAJOR |
| [`tssecurity:S6549`](tssecurity_S6549.md) | Accessing files should not lead to filesystem oracle attacks | VULNERABILITY | MAJOR |
| [`tssecurity:S6641`](tssecurity_S6641.md) | Connection strings should not be vulnerable to injection attacks | VULNERABILITY | MAJOR |
| [`tssecurity:S6776`](tssecurity_S6776.md) | Stack traces should not be disclosed | VULNERABILITY | MINOR |
| [`tssecurity:S7044`](tssecurity_S7044.md) | Server-side requests should not be vulnerable to traversing attacks | VULNERABILITY | MAJOR |
| [`tssecurity:S7518`](tssecurity_S7518.md) | Privileged prompts should not be vulnerable to injection attacks | VULNERABILITY | MINOR |
| [`tssecurity:S8348`](tssecurity_S8348.md) | CORS policies should not be vulnerable to injections | VULNERABILITY | MINOR |
| [`tssecurity:S8349`](tssecurity_S8349.md) | Content-Security policies should not be vulnerable to injections | VULNERABILITY | MINOR |
| [`tssecurity:S8378`](tssecurity_S8378.md) | DOM XPath queries should not be vulnerable to injection attacks | VULNERABILITY | MINOR |
| [`tssecurity:S8387`](tssecurity_S8387.md) | Inter-process communication should not be vulnerable to injection attacks | VULNERABILITY | MINOR |
| [`typescript:S100`](typescript_S100.md) | Function and method names should comply with a naming convention | CODE_SMELL | MINOR |
| [`typescript:S101`](typescript_S101.md) | Class names should comply with a naming convention | CODE_SMELL | MINOR |
| [`typescript:S103`](typescript_S103.md) | Lines should not be too long | CODE_SMELL | MAJOR |
| [`typescript:S104`](typescript_S104.md) | Files should not have too many lines of code | CODE_SMELL | MAJOR |
| [`typescript:S105`](typescript_S105.md) | Tabulation characters should not be used | CODE_SMELL | MINOR |
| [`typescript:S106`](typescript_S106.md) | Standard outputs should not be used directly to log anything | CODE_SMELL | MAJOR |
| [`typescript:S1066`](typescript_S1066.md) | Mergeable "if" statements should be combined | CODE_SMELL | MAJOR |
| [`typescript:S1067`](typescript_S1067.md) | Expressions should not be too complex | CODE_SMELL | CRITICAL |
| [`typescript:S1068`](typescript_S1068.md) | Unused private class members should be removed | CODE_SMELL | MAJOR |
| [`typescript:S107`](typescript_S107.md) | Functions should not have too many parameters | CODE_SMELL | MAJOR |
| [`typescript:S1077`](typescript_S1077.md) | Image, area, button with image and object elements should have an alternative text | CODE_SMELL | MINOR |
| [`typescript:S108`](typescript_S108.md) | Nested blocks of code should not be left empty | CODE_SMELL | MAJOR |
| [`typescript:S1082`](typescript_S1082.md) | Mouse events should have corresponding keyboard events | BUG | MINOR |
| [`typescript:S109`](typescript_S109.md) | Magic numbers should not be used | CODE_SMELL | MAJOR |
| [`typescript:S1090`](typescript_S1090.md) | iFrames must have a title | CODE_SMELL | MINOR |
| [`typescript:S1105`](typescript_S1105.md) | An open curly brace should be located at the end of a line | CODE_SMELL | MINOR |
| [`typescript:S1110`](typescript_S1110.md) | Redundant pairs of parentheses should be removed | CODE_SMELL | MAJOR |
| [`typescript:S1116`](typescript_S1116.md) | Extra semicolons should be removed | CODE_SMELL | MINOR |
| [`typescript:S1117`](typescript_S1117.md) | Variables should not be shadowed | CODE_SMELL | MAJOR |
| [`typescript:S1119`](typescript_S1119.md) | Labels should not be used | CODE_SMELL | MAJOR |
| [`typescript:S1121`](typescript_S1121.md) | Assignments should not be made from within sub-expressions | CODE_SMELL | MAJOR |
| [`typescript:S1125`](typescript_S1125.md) | Boolean literals should not be used in comparisons | CODE_SMELL | MINOR |
| [`typescript:S1128`](typescript_S1128.md) | Unnecessary imports should be removed | CODE_SMELL | MINOR |
| [`typescript:S113`](typescript_S113.md) | Files should end with a newline | CODE_SMELL | MINOR |
| [`typescript:S1131`](typescript_S1131.md) | Lines should not end with trailing whitespaces | CODE_SMELL | MINOR |
| [`typescript:S1134`](typescript_S1134.md) | Track uses of "FIXME" tags | CODE_SMELL | MAJOR |
| [`typescript:S1135`](typescript_S1135.md) | Track uses of "TODO" tags | CODE_SMELL | INFO |
| [`typescript:S1143`](typescript_S1143.md) | Jump statements should not occur in "finally" blocks | BUG | CRITICAL |
| [`typescript:S1154`](typescript_S1154.md) | Results of operations on strings should not be ignored | BUG | MAJOR |
| [`typescript:S117`](typescript_S117.md) | Variable, property and parameter names should comply with a naming convention | CODE_SMELL | MINOR |
| [`typescript:S1172`](typescript_S1172.md) | Unused function parameters should be removed | CODE_SMELL | MAJOR |
| [`typescript:S1186`](typescript_S1186.md) | Functions should not be empty | CODE_SMELL | CRITICAL |
| [`typescript:S1192`](typescript_S1192.md) | String literals should not be duplicated | CODE_SMELL | CRITICAL |
| [`typescript:S1199`](typescript_S1199.md) | Nested code blocks should not be used | CODE_SMELL | MINOR |
| [`typescript:S121`](typescript_S121.md) | Control structures should use curly braces | CODE_SMELL | CRITICAL |
| [`typescript:S1219`](typescript_S1219.md) | "switch" statements should not contain non-case labels | CODE_SMELL | BLOCKER |
| [`typescript:S122`](typescript_S122.md) | Statements should be on separate lines | CODE_SMELL | MAJOR |
| [`typescript:S1226`](typescript_S1226.md) | Initial values of parameters, caught exceptions, and loop variables should not be ignored | BUG | MINOR |
| [`typescript:S125`](typescript_S125.md) | Sections of code should not be commented out | CODE_SMELL | MAJOR |
| [`typescript:S126`](typescript_S126.md) | "if ... else if" constructs should end with "else" clauses | CODE_SMELL | CRITICAL |
| [`typescript:S1264`](typescript_S1264.md) | A "while" loop should be used instead of a "for" loop | CODE_SMELL | MINOR |
| [`typescript:S128`](typescript_S128.md) | Switch cases should end with an unconditional "break" statement | CODE_SMELL | BLOCKER |
| [`typescript:S1291`](typescript_S1291.md) | Track uses of "NOSONAR" comments | CODE_SMELL | MAJOR |
| [`typescript:S1301`](typescript_S1301.md) | "if" statements should be preferred over "switch" when simpler | CODE_SMELL | MINOR |
| [`typescript:S131`](typescript_S131.md) | "switch" statements should have "default" clauses | CODE_SMELL | CRITICAL |
| [`typescript:S1313`](typescript_S1313.md) | Using hardcoded IP addresses is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S1314`](typescript_S1314.md) | Octal values should not be used | CODE_SMELL | BLOCKER |
| [`typescript:S134`](typescript_S134.md) | Control flow statements "if", "for", "while", "switch" and "try" should not be nested too deeply | CODE_SMELL | CRITICAL |
| [`typescript:S135`](typescript_S135.md) | Loops should not contain more than a single "break" or "continue" statement | CODE_SMELL | MINOR |
| [`typescript:S138`](typescript_S138.md) | Functions should not have too many lines of code | CODE_SMELL | MAJOR |
| [`typescript:S139`](typescript_S139.md) | Comments should not be located at the end of lines of code | CODE_SMELL | MINOR |
| [`typescript:S1438`](typescript_S1438.md) | Statements should end with semicolons | CODE_SMELL | MINOR |
| [`typescript:S1439`](typescript_S1439.md) | Only "while", "do", "for" and "switch" statements should be labelled | CODE_SMELL | MAJOR |
| [`typescript:S1440`](typescript_S1440.md) | "===" and "!==" should be used instead of "==" and "!=" | CODE_SMELL | MAJOR |
| [`typescript:S1441`](typescript_S1441.md) | Quotes for string literals should be used consistently | CODE_SMELL | MAJOR |
| [`typescript:S1444`](typescript_S1444.md) | Public "static" fields should be read-only | CODE_SMELL | MINOR |
| [`typescript:S1451`](typescript_S1451.md) | Track lack of copyright and license headers | CODE_SMELL | BLOCKER |
| [`typescript:S1472`](typescript_S1472.md) | Function call arguments should not start on new lines | CODE_SMELL | MINOR |
| [`typescript:S1479`](typescript_S1479.md) | "switch" statements should not have too many "case" clauses | CODE_SMELL | MAJOR |
| [`typescript:S1488`](typescript_S1488.md) | Local variables should not be declared and then immediately returned or thrown | CODE_SMELL | MINOR |
| [`typescript:S1515`](typescript_S1515.md) | Functions should not be defined inside loops | CODE_SMELL | MAJOR |
| [`typescript:S1516`](typescript_S1516.md) | Multiline string literals should not be used | CODE_SMELL | MINOR |
| [`typescript:S1523`](typescript_S1523.md) | Dynamically executing code is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S1525`](typescript_S1525.md) | Debugger statements should not be used | VULNERABILITY | MINOR |
| [`typescript:S1526`](typescript_S1526.md) | Variables declared with "var" should be declared before they are used | CODE_SMELL | BLOCKER |
| [`typescript:S1528`](typescript_S1528.md) | Array constructors should not be used | CODE_SMELL | MINOR |
| [`typescript:S1529`](typescript_S1529.md) | Bitwise operators should not be used in boolean contexts | BUG | MAJOR |
| [`typescript:S1530`](typescript_S1530.md) | Function declarations should not be made within blocks | BUG | MINOR |
| [`typescript:S1533`](typescript_S1533.md) | Wrapper objects should not be used for primitive types | CODE_SMELL | MINOR |
| [`typescript:S1534`](typescript_S1534.md) | Member names should not be duplicated within a class or object literal | BUG | MAJOR |
| [`typescript:S1535`](typescript_S1535.md) | "for...in" loops should filter properties before acting on them | BUG | MAJOR |
| [`typescript:S1537`](typescript_S1537.md) | Trailing commas should not be used | CODE_SMELL | MINOR |
| [`typescript:S1539`](typescript_S1539.md) | "strict" mode should be used with caution | CODE_SMELL | CRITICAL |
| [`typescript:S1541`](typescript_S1541.md) | Cyclomatic Complexity of functions should not be too high | CODE_SMELL | CRITICAL |
| [`typescript:S1607`](typescript_S1607.md) | Tests should not be skipped without providing a reason | CODE_SMELL | MAJOR |
| [`typescript:S1656`](typescript_S1656.md) | Variables should not be self-assigned | BUG | MAJOR |
| [`typescript:S1751`](typescript_S1751.md) | Loops with at most one iteration should be refactored | BUG | MAJOR |
| [`typescript:S1763`](typescript_S1763.md) | All code should be reachable | BUG | MAJOR |
| [`typescript:S1764`](typescript_S1764.md) | Identical expressions should not be used on both sides of a binary operator | BUG | MAJOR |
| [`typescript:S1774`](typescript_S1774.md) | The ternary operator should not be used | CODE_SMELL | MAJOR |
| [`typescript:S1788`](typescript_S1788.md) | Function parameters with default values should be last | CODE_SMELL | MAJOR |
| [`typescript:S1821`](typescript_S1821.md) | "switch" statements should not be nested | CODE_SMELL | CRITICAL |
| [`typescript:S1848`](typescript_S1848.md) | Objects should not be created to be dropped immediately without being used | BUG | MAJOR |
| [`typescript:S1854`](typescript_S1854.md) | Unused assignments should be removed | CODE_SMELL | MAJOR |
| [`typescript:S1862`](typescript_S1862.md) | "if/else if" chains and "switch" cases should not have the same condition | BUG | MAJOR |
| [`typescript:S1871`](typescript_S1871.md) | Two branches in a conditional structure should not have exactly the same implementation | CODE_SMELL | MAJOR |
| [`typescript:S1874`](typescript_S1874.md) | Deprecated APIs should not be used | CODE_SMELL | MINOR |
| [`typescript:S1940`](typescript_S1940.md) | Boolean checks should not be inverted | CODE_SMELL | MINOR |
| [`typescript:S1994`](typescript_S1994.md) | "for" loop increment clauses should modify the loops' counters | CODE_SMELL | CRITICAL |
| [`typescript:S2004`](typescript_S2004.md) | Functions should not be nested too deeply | CODE_SMELL | CRITICAL |
| [`typescript:S2068`](typescript_S2068.md) | Credentials should not be hard-coded | VULNERABILITY | MAJOR |
| [`typescript:S2077`](typescript_S2077.md) | Formatting SQL queries is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S2092`](typescript_S2092.md) | Creating cookies without the "secure" flag is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S2094`](typescript_S2094.md) | Classes should not be empty | CODE_SMELL | MINOR |
| [`typescript:S2123`](typescript_S2123.md) | Values should not be uselessly incremented | BUG | MAJOR |
| [`typescript:S2137`](typescript_S2137.md) | Special identifiers should not be bound or assigned | BUG | MAJOR |
| [`typescript:S2138`](typescript_S2138.md) | "undefined" should not be assigned | CODE_SMELL | MINOR |
| [`typescript:S2187`](typescript_S2187.md) | Test files should contain at least one test case | CODE_SMELL | BLOCKER |
| [`typescript:S2201`](typescript_S2201.md) | Return values from functions without side effects should not be ignored | BUG | MAJOR |
| [`typescript:S2208`](typescript_S2208.md) | Wildcard imports should not be used | CODE_SMELL | CRITICAL |
| [`typescript:S2234`](typescript_S2234.md) | Parameters should be passed in the correct order | CODE_SMELL | MAJOR |
| [`typescript:S2245`](typescript_S2245.md) | Using pseudorandom number generators (PRNGs) is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S2251`](typescript_S2251.md) | A "for" loop update clause should move the counter in the right direction | BUG | MAJOR |
| [`typescript:S2255`](typescript_S2255.md) | Writing cookies is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S2260`](typescript_S2260.md) | JavaScript parser failure | CODE_SMELL | MAJOR |
| [`typescript:S2301`](typescript_S2301.md) | Methods should not contain selector parameters | CODE_SMELL | MAJOR |
| [`typescript:S2310`](typescript_S2310.md) | Loop counters should not be assigned within the loop body | CODE_SMELL | MAJOR |
| [`typescript:S2376`](typescript_S2376.md) | Property getters and setters should come in pairs | CODE_SMELL | MAJOR |
| [`typescript:S2392`](typescript_S2392.md) | Variables should be used in the blocks where they are declared | CODE_SMELL | MAJOR |
| [`typescript:S2424`](typescript_S2424.md) | Built-in objects should not be overridden | BUG | MAJOR |
| [`typescript:S2427`](typescript_S2427.md) | The base should be provided to "parseInt" | BUG | MINOR |
| [`typescript:S2430`](typescript_S2430.md) | Constructor names should start with an upper case letter | CODE_SMELL | CRITICAL |
| [`typescript:S2486`](typescript_S2486.md) | Exceptions should not be ignored | CODE_SMELL | MINOR |
| [`typescript:S2589`](typescript_S2589.md) | Boolean expressions should not be gratuitous | CODE_SMELL | MAJOR |
| [`typescript:S2598`](typescript_S2598.md) | File uploads should be restricted | VULNERABILITY | CRITICAL |
| [`typescript:S2612`](typescript_S2612.md) | File permissions should not be set to world-accessible values | VULNERABILITY | MAJOR |
| [`typescript:S2639`](typescript_S2639.md) | Empty character classes should not be used | BUG | MAJOR |
| [`typescript:S2681`](typescript_S2681.md) | Multiline blocks should be enclosed in curly braces | CODE_SMELL | MAJOR |
| [`typescript:S2685`](typescript_S2685.md) | "arguments.caller" and "arguments.callee" should not be used | CODE_SMELL | MAJOR |
| [`typescript:S2688`](typescript_S2688.md) | "NaN" should not be used in comparisons | BUG | MAJOR |
| [`typescript:S2692`](typescript_S2692.md) | "indexOf" checks should not be for positive numbers | CODE_SMELL | MAJOR |
| [`typescript:S2699`](typescript_S2699.md) | Tests should include assertions | CODE_SMELL | BLOCKER |
| [`typescript:S2737`](typescript_S2737.md) | "catch" clauses should do more than rethrow | CODE_SMELL | MINOR |
| [`typescript:S2755`](typescript_S2755.md) | XML parsers should not be vulnerable to XXE attacks | VULNERABILITY | BLOCKER |
| [`typescript:S2757`](typescript_S2757.md) | Non-existent operators '=+', '=-' and '=!' should not be used | BUG | MAJOR |
| [`typescript:S2817`](typescript_S2817.md) | Web SQL databases should not be used | VULNERABILITY | BLOCKER |
| [`typescript:S2819`](typescript_S2819.md) | Origins should be verified during cross-origin communications | VULNERABILITY | CRITICAL |
| [`typescript:S2870`](typescript_S2870.md) | "delete" should not be used on arrays | CODE_SMELL | MAJOR |
| [`typescript:S2871`](typescript_S2871.md) | "Array.prototype.sort()" and "Array.prototype.toSorted()" should use a compare function | BUG | CRITICAL |
| [`typescript:S2933`](typescript_S2933.md) | Fields that are only assigned in the constructor should be "readonly" | CODE_SMELL | MAJOR |
| [`typescript:S2966`](typescript_S2966.md) | Non-null assertions should not be used | CODE_SMELL | MINOR |
| [`typescript:S2970`](typescript_S2970.md) | Assertions should be complete | CODE_SMELL | BLOCKER |
| [`typescript:S2990`](typescript_S2990.md) | The global "this" object should not be used | CODE_SMELL | MINOR |
| [`typescript:S2999`](typescript_S2999.md) | "new" should only be used with functions and classes | BUG | MAJOR |
| [`typescript:S3001`](typescript_S3001.md) | "delete" should be used only with object properties | BUG | MINOR |
| [`typescript:S3003`](typescript_S3003.md) | Comparison operators should not be used with strings | CODE_SMELL | MAJOR |
| [`typescript:S3257`](typescript_S3257.md) | Primitive types should be omitted from initialized or defaulted declarations | CODE_SMELL | MINOR |
| [`typescript:S3317`](typescript_S3317.md) | Default export names and file names should match | CODE_SMELL | MINOR |
| [`typescript:S3330`](typescript_S3330.md) | Creating cookies without the "HttpOnly" flag is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S3353`](typescript_S3353.md) | Unchanged variables should be marked as "const" | CODE_SMELL | CRITICAL |
| [`typescript:S3358`](typescript_S3358.md) | Ternary operators should not be nested | CODE_SMELL | MAJOR |
| [`typescript:S3402`](typescript_S3402.md) | Strings and non-strings should not be added | CODE_SMELL | MINOR |
| [`typescript:S3415`](typescript_S3415.md) | Assertion arguments should be passed in the correct order | CODE_SMELL | MAJOR |
| [`typescript:S3498`](typescript_S3498.md) | Object literal shorthand syntax should be used | CODE_SMELL | MINOR |
| [`typescript:S3499`](typescript_S3499.md) | Shorthand object properties should be grouped at the beginning or end of an object declaration | CODE_SMELL | MINOR |
| [`typescript:S3504`](typescript_S3504.md) | Variables should be declared with "let" or "const" | CODE_SMELL | CRITICAL |
| [`typescript:S3512`](typescript_S3512.md) | Template strings should be used instead of concatenation | CODE_SMELL | MINOR |
| [`typescript:S3513`](typescript_S3513.md) | "arguments" should not be accessed directly | CODE_SMELL | MAJOR |
| [`typescript:S3514`](typescript_S3514.md) | Destructuring syntax should be used for assignments | CODE_SMELL | MINOR |
| [`typescript:S3516`](typescript_S3516.md) | Function returns should not be invariant | CODE_SMELL | BLOCKER |
| [`typescript:S3524`](typescript_S3524.md) | Braces and parentheses should be used consistently with arrow functions | CODE_SMELL | MINOR |
| [`typescript:S3525`](typescript_S3525.md) | Class methods should be used instead of "prototype" assignments | CODE_SMELL | CRITICAL |
| [`typescript:S3531`](typescript_S3531.md) | Generators should explicitly "yield" a value | BUG | MAJOR |
| [`typescript:S3533`](typescript_S3533.md) | "import" should be used to include external code | CODE_SMELL | MINOR |
| [`typescript:S3579`](typescript_S3579.md) | Array indexes should be numeric | CODE_SMELL | MAJOR |
| [`typescript:S3616`](typescript_S3616.md) | Comma and logical OR operators should not be used in switch cases | BUG | MAJOR |
| [`typescript:S3626`](typescript_S3626.md) | Jump statements should not be redundant | CODE_SMELL | MINOR |
| [`typescript:S3696`](typescript_S3696.md) | Literals should not be thrown | CODE_SMELL | MAJOR |
| [`typescript:S3699`](typescript_S3699.md) | The return value of void functions should not be used | BUG | MAJOR |
| [`typescript:S3723`](typescript_S3723.md) | Trailing commas should be used | CODE_SMELL | MAJOR |
| [`typescript:S3735`](typescript_S3735.md) | "void" should not be used | CODE_SMELL | CRITICAL |
| [`typescript:S3776`](typescript_S3776.md) | Cognitive Complexity of functions should not be too high | CODE_SMELL | CRITICAL |
| [`typescript:S3786`](typescript_S3786.md) | Template literal placeholder syntax should not be used in regular strings | BUG | MAJOR |
| [`typescript:S3799`](typescript_S3799.md) | Destructuring patterns should not be empty | BUG | MAJOR |
| [`typescript:S3801`](typescript_S3801.md) | Functions should use "return" consistently | CODE_SMELL | MAJOR |
| [`typescript:S3812`](typescript_S3812.md) | Parentheses should be used when negating "in" and "instanceof" operations | BUG | CRITICAL |
| [`typescript:S3854`](typescript_S3854.md) | "super()" should be invoked appropriately | BUG | CRITICAL |
| [`typescript:S3863`](typescript_S3863.md) | Imports from the same module should be merged | CODE_SMELL | MINOR |
| [`typescript:S3923`](typescript_S3923.md) | All branches in a conditional structure should not have exactly the same implementation | BUG | MAJOR |
| [`typescript:S3972`](typescript_S3972.md) | Conditionals should start on new lines | CODE_SMELL | CRITICAL |
| [`typescript:S3973`](typescript_S3973.md) | A conditionally executed single line should be denoted by indentation | CODE_SMELL | CRITICAL |
| [`typescript:S3981`](typescript_S3981.md) | Collection size and array length comparisons should make sense | BUG | MAJOR |
| [`typescript:S3984`](typescript_S3984.md) | Errors should not be created without being thrown | BUG | MAJOR |
| [`typescript:S4023`](typescript_S4023.md) | Interfaces should not be empty | CODE_SMELL | MINOR |
| [`typescript:S4030`](typescript_S4030.md) | Collection contents should be used | CODE_SMELL | MAJOR |
| [`typescript:S4036`](typescript_S4036.md) | Searching OS commands in PATH is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S4043`](typescript_S4043.md) | Array-mutating methods should not be used misleadingly | CODE_SMELL | MAJOR |
| [`typescript:S4084`](typescript_S4084.md) | Media elements should have captions | CODE_SMELL | MINOR |
| [`typescript:S4123`](typescript_S4123.md) | "await" should only be used with promises | CODE_SMELL | CRITICAL |
| [`typescript:S4124`](typescript_S4124.md) | Constructors should not be declared inside interfaces | BUG | MAJOR |
| [`typescript:S4136`](typescript_S4136.md) | Method overloads should be grouped together | CODE_SMELL | MINOR |
| [`typescript:S4137`](typescript_S4137.md) | Type assertions should use "as" | CODE_SMELL | MINOR |
| [`typescript:S4138`](typescript_S4138.md) | "for of" should be used with Iterables | CODE_SMELL | MINOR |
| [`typescript:S4139`](typescript_S4139.md) | "for in" should not be used with iterables | CODE_SMELL | MAJOR |
| [`typescript:S4140`](typescript_S4140.md) | Sparse arrays should not be created with extra commas | CODE_SMELL | MAJOR |
| [`typescript:S4143`](typescript_S4143.md) | Collection elements should not be replaced unconditionally | BUG | MAJOR |
| [`typescript:S4144`](typescript_S4144.md) | Functions should not have identical implementations | CODE_SMELL | MAJOR |
| [`typescript:S4156`](typescript_S4156.md) | "module" should not be used | CODE_SMELL | MINOR |
| [`typescript:S4157`](typescript_S4157.md) | Default type parameters should be omitted | CODE_SMELL | MINOR |
| [`typescript:S4158`](typescript_S4158.md) | Empty collections should not be accessed or iterated | BUG | MINOR |
| [`typescript:S4165`](typescript_S4165.md) | Assignments should not be redundant | CODE_SMELL | MAJOR |
| [`typescript:S4204`](typescript_S4204.md) | The "any" type should not be used | CODE_SMELL | MAJOR |
| [`typescript:S4275`](typescript_S4275.md) | Getters and setters should access the expected fields | BUG | CRITICAL |
| [`typescript:S4322`](typescript_S4322.md) | Type predicates should be used | CODE_SMELL | MINOR |
| [`typescript:S4323`](typescript_S4323.md) | Type aliases should be used | CODE_SMELL | MINOR |
| [`typescript:S4324`](typescript_S4324.md) | Primitive return types should be used | CODE_SMELL | MINOR |
| [`typescript:S4325`](typescript_S4325.md) | Redundant casts and non-null assertions should be avoided | CODE_SMELL | MINOR |
| [`typescript:S4326`](typescript_S4326.md) | "await" should not be used redundantly | CODE_SMELL | MINOR |
| [`typescript:S4327`](typescript_S4327.md) | "this" should not be assigned to variables | CODE_SMELL | MAJOR |
| [`typescript:S4328`](typescript_S4328.md) | Dependencies should be explicit | CODE_SMELL | MAJOR |
| [`typescript:S4335`](typescript_S4335.md) | Type intersections should use meaningful types | BUG | CRITICAL |
| [`typescript:S4423`](typescript_S4423.md) | Weak SSL/TLS protocols should not be used | VULNERABILITY | CRITICAL |
| [`typescript:S4426`](typescript_S4426.md) | Cryptographic keys should be robust | VULNERABILITY | CRITICAL |
| [`typescript:S4502`](typescript_S4502.md) | Disabling CSRF protections is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S4507`](typescript_S4507.md) | Delivering code in production with debug features activated is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S4524`](typescript_S4524.md) | "default" clauses should be last | CODE_SMELL | CRITICAL |
| [`typescript:S4619`](typescript_S4619.md) | "in" should not be used on arrays | CODE_SMELL | MAJOR |
| [`typescript:S4621`](typescript_S4621.md) | Union and intersection types should not include duplicated constituents | CODE_SMELL | CRITICAL |
| [`typescript:S4622`](typescript_S4622.md) | Union types should not have too many elements | CODE_SMELL | MAJOR |
| [`typescript:S4623`](typescript_S4623.md) | "undefined" should not be passed as the value of optional parameters | CODE_SMELL | MAJOR |
| [`typescript:S4624`](typescript_S4624.md) | Template literals should not be nested | CODE_SMELL | MAJOR |
| [`typescript:S4634`](typescript_S4634.md) | Shorthand promises should be used | CODE_SMELL | MAJOR |
| [`typescript:S4721`](typescript_S4721.md) | Using shell interpreter when executing OS commands is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S4782`](typescript_S4782.md) | Optional property declarations should not use both '?' and 'undefined' syntax | CODE_SMELL | MAJOR |
| [`typescript:S4784`](typescript_S4784.md) | Using regular expressions is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S4787`](typescript_S4787.md) | Encrypting data is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S4790`](typescript_S4790.md) | Using weak hashing algorithms is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S4798`](typescript_S4798.md) | Optional boolean parameters should have default value | CODE_SMELL | MAJOR |
| [`typescript:S4817`](typescript_S4817.md) | Executing XPath expressions is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S4818`](typescript_S4818.md) | Using Sockets is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S4822`](typescript_S4822.md) | Promise rejections should not be caught by "try" blocks | BUG | MAJOR |
| [`typescript:S4823`](typescript_S4823.md) | Using command line arguments is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S4829`](typescript_S4829.md) | Reading the Standard Input is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S4830`](typescript_S4830.md) | Server certificates should be verified during SSL/TLS connections | VULNERABILITY | CRITICAL |
| [`typescript:S5042`](typescript_S5042.md) | Expanding archive files without controlling resource consumption is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S5122`](typescript_S5122.md) | Having a permissive Cross-Origin Resource Sharing policy is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5148`](typescript_S5148.md) | Authorizing an opened window to access back to the originating window is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5247`](typescript_S5247.md) | Disabling auto-escaping in template engines is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S5254`](typescript_S5254.md) | HTML elements should have a valid language attribute | CODE_SMELL | MAJOR |
| [`typescript:S5256`](typescript_S5256.md) | Tables should have headers | BUG | MAJOR |
| [`typescript:S5257`](typescript_S5257.md) | HTML "<table>" should not be used for layout purposes | CODE_SMELL | MAJOR |
| [`typescript:S5260`](typescript_S5260.md) | Table cells should reference their headers | BUG | CRITICAL |
| [`typescript:S5264`](typescript_S5264.md) | "<object>" tags should provide an alternative content | CODE_SMELL | MINOR |
| [`typescript:S5332`](typescript_S5332.md) | Using clear-text protocols is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S5443`](typescript_S5443.md) | Using publicly writable directories is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S5527`](typescript_S5527.md) | Server hostnames should be verified during SSL/TLS connections | VULNERABILITY | CRITICAL |
| [`typescript:S5542`](typescript_S5542.md) | Encryption algorithms should be used with secure mode and padding scheme | VULNERABILITY | CRITICAL |
| [`typescript:S5547`](typescript_S5547.md) | Cipher algorithms should be robust | VULNERABILITY | CRITICAL |
| [`typescript:S5604`](typescript_S5604.md) | Using intrusive permissions is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S5659`](typescript_S5659.md) | JWT should be signed and verified with strong cipher algorithms | VULNERABILITY | CRITICAL |
| [`typescript:S5689`](typescript_S5689.md) | Disclosing fingerprints from web application technologies is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5691`](typescript_S5691.md) | Statically serving hidden files is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S5693`](typescript_S5693.md) | Allowing requests with excessive content length is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S5725`](typescript_S5725.md) | Using remote artifacts without integrity checks is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5728`](typescript_S5728.md) | Disabling content security policy fetch directives is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5730`](typescript_S5730.md) | Allowing mixed-content is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5732`](typescript_S5732.md) | Disabling content security policy frame-ancestors directive is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5734`](typescript_S5734.md) | Allowing browsers to sniff MIME types is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5736`](typescript_S5736.md) | Disabling strict HTTP no-referrer policy is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5739`](typescript_S5739.md) | Disabling Strict-Transport-Security policy is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5742`](typescript_S5742.md) | Disabling Certificate Transparency monitoring is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5743`](typescript_S5743.md) | Allowing browsers to perform DNS prefetching is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5757`](typescript_S5757.md) | Allowing confidential information to be logged is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5759`](typescript_S5759.md) | Forwarding client IP address is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S5842`](typescript_S5842.md) | Repeated patterns in regular expressions should not match the empty string | BUG | MINOR |
| [`typescript:S5843`](typescript_S5843.md) | Regular expressions should not be too complicated | CODE_SMELL | MAJOR |
| [`typescript:S5850`](typescript_S5850.md) | Alternatives in regular expressions should be grouped when used with anchors | BUG | MAJOR |
| [`typescript:S5852`](typescript_S5852.md) | Using slow regular expressions is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S5856`](typescript_S5856.md) | Regular expressions should be syntactically valid | BUG | CRITICAL |
| [`typescript:S5860`](typescript_S5860.md) | Names of regular expressions named groups should be used | CODE_SMELL | MAJOR |
| [`typescript:S5863`](typescript_S5863.md) | Assertions should not be given twice the same argument | BUG | MAJOR |
| [`typescript:S5867`](typescript_S5867.md) | Regular expressions using Unicode character classes or property escapes should enable the unicode flag | BUG | MINOR |
| [`typescript:S5868`](typescript_S5868.md) | Unicode Grapheme Clusters should be avoided inside regex character classes | BUG | MAJOR |
| [`typescript:S5869`](typescript_S5869.md) | Character classes in regular expressions should not contain the same character twice | CODE_SMELL | MAJOR |
| [`typescript:S5876`](typescript_S5876.md) | A new session should be created during user authentication | VULNERABILITY | CRITICAL |
| [`typescript:S5958`](typescript_S5958.md) | Tests should check which exception is thrown | CODE_SMELL | MAJOR |
| [`typescript:S5973`](typescript_S5973.md) | Tests should be stable | CODE_SMELL | MAJOR |
| [`typescript:S6019`](typescript_S6019.md) | Reluctant quantifiers in regular expressions should be followed by an expression that can't match the empty string | CODE_SMELL | MAJOR |
| [`typescript:S6035`](typescript_S6035.md) | Single-character alternations in regular expressions should be replaced with character classes | CODE_SMELL | MAJOR |
| [`typescript:S6079`](typescript_S6079.md) | Tests should not execute any code after "done()" is called | CODE_SMELL | CRITICAL |
| [`typescript:S6080`](typescript_S6080.md) | Disabling Mocha timeouts should be explicit | BUG | MAJOR |
| [`typescript:S6092`](typescript_S6092.md) | Chai assertions should have only one reason to succeed | CODE_SMELL | MAJOR |
| [`typescript:S6245`](typescript_S6245.md) | Disabling server-side encryption of S3 buckets is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S6249`](typescript_S6249.md) | Authorizing HTTP communications with S3 buckets is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S6252`](typescript_S6252.md) | Disabling versioning of S3 buckets is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`typescript:S6265`](typescript_S6265.md) | Granting access to S3 buckets to all or authenticated users is security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`typescript:S6268`](typescript_S6268.md) | Disabling Angular built-in sanitization is security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`typescript:S6270`](typescript_S6270.md) | Policies authorizing public access to resources are security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`typescript:S6275`](typescript_S6275.md) | Using unencrypted EBS volumes is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S6281`](typescript_S6281.md) | Allowing public ACLs or policies on a S3 bucket is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`typescript:S6299`](typescript_S6299.md) | Disabling Vue.js built-in escaping is security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`typescript:S6302`](typescript_S6302.md) | Policies granting all privileges are security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`typescript:S6303`](typescript_S6303.md) | Using unencrypted RDS DB resources is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S6304`](typescript_S6304.md) | Policies granting access to all resources of an account are security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`typescript:S6308`](typescript_S6308.md) | Using unencrypted Opensearch domains is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S6317`](typescript_S6317.md) | AWS IAM policies should limit the scope of permissions given | VULNERABILITY | CRITICAL |
| [`typescript:S6319`](typescript_S6319.md) | Using unencrypted SageMaker notebook instances is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S6321`](typescript_S6321.md) | Administration services access should be restricted to specific IP addresses | VULNERABILITY | MINOR |
| [`typescript:S6323`](typescript_S6323.md) | Alternation in regular expressions should not contain empty alternatives | BUG | MAJOR |
| [`typescript:S6324`](typescript_S6324.md) | Regular expressions should not contain control characters | BUG | MAJOR |
| [`typescript:S6325`](typescript_S6325.md) | Regular expression literals should be used when possible | CODE_SMELL | MINOR |
| [`typescript:S6326`](typescript_S6326.md) | Regular expressions should not contain multiple spaces | CODE_SMELL | MAJOR |
| [`typescript:S6327`](typescript_S6327.md) | Using unencrypted SNS topics is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S6328`](typescript_S6328.md) | Replacement strings should reference existing regular expression groups | BUG | MAJOR |
| [`typescript:S6329`](typescript_S6329.md) | Allowing public network access to cloud resources is security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`typescript:S6330`](typescript_S6330.md) | Using unencrypted SQS queues is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S6331`](typescript_S6331.md) | Regular expressions should not contain empty groups | CODE_SMELL | MAJOR |
| [`typescript:S6332`](typescript_S6332.md) | Using unencrypted EFS file systems is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`typescript:S6333`](typescript_S6333.md) | Creating public APIs is security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`typescript:S6351`](typescript_S6351.md) | Regular expressions with the global flag should be used with caution | BUG | MAJOR |
| [`typescript:S6353`](typescript_S6353.md) | Regular expression quantifiers and character classes should be used concisely | CODE_SMELL | MINOR |
| [`typescript:S6397`](typescript_S6397.md) | Character classes in regular expressions should not contain only one character | CODE_SMELL | MAJOR |
| [`typescript:S6418`](typescript_S6418.md) | Secrets should not be hard-coded | VULNERABILITY | BLOCKER |
| [`typescript:S6426`](typescript_S6426.md) | Exclusive tests should not be committed to version control | BUG | MAJOR |
| [`typescript:S6435`](typescript_S6435.md) | React "render" functions should return a value | BUG | MAJOR |
| [`typescript:S6437`](typescript_S6437.md) | Credentials should not be hard-coded | VULNERABILITY | BLOCKER |
| [`typescript:S6438`](typescript_S6438.md) | Comments inside JSX expressions should be enclosed in curly braces | BUG | MAJOR |
| [`typescript:S6439`](typescript_S6439.md) | React components should not render non-boolean condition values | BUG | MAJOR |
| [`typescript:S6440`](typescript_S6440.md) | React Hooks should be properly called | BUG | MAJOR |
| [`typescript:S6441`](typescript_S6441.md) | Unused methods of React components should be removed | CODE_SMELL | MAJOR |
| [`typescript:S6442`](typescript_S6442.md) | React's useState hook should not be used directly in the render function or body of a component | BUG | MAJOR |
| [`typescript:S6443`](typescript_S6443.md) | React state setter function should not be called with its matching state variable | BUG | MAJOR |
| [`typescript:S6477`](typescript_S6477.md) | JSX list components should have a key property | CODE_SMELL | MAJOR |
| [`typescript:S6478`](typescript_S6478.md) | React components should not be nested | CODE_SMELL | MAJOR |
| [`typescript:S6479`](typescript_S6479.md) | JSX list components should not use array indexes as key | CODE_SMELL | MAJOR |
| [`typescript:S6480`](typescript_S6480.md) | Disallow `.bind()` and arrow functions in JSX props | CODE_SMELL | MAJOR |
| [`typescript:S6481`](typescript_S6481.md) | React Context Provider values should have stable identities | CODE_SMELL | MAJOR |
| [`typescript:S6486`](typescript_S6486.md) | JSX list components keys should match up between renders | CODE_SMELL | MAJOR |
| [`typescript:S6509`](typescript_S6509.md) | Extra boolean casts should be removed | CODE_SMELL | MINOR |
| [`typescript:S6522`](typescript_S6522.md) | Import variables should not be reassigned | CODE_SMELL | MAJOR |
| [`typescript:S6523`](typescript_S6523.md) | Optional chaining should not be used if returning "undefined" throws an error | BUG | MAJOR |
| [`typescript:S6534`](typescript_S6534.md) | Numbers should not lose precision | BUG | MAJOR |
| [`typescript:S6535`](typescript_S6535.md) | Unnecessary character escapes should be removed | CODE_SMELL | MAJOR |
| [`typescript:S6544`](typescript_S6544.md) | Promises should not be misused | BUG | MAJOR |
| [`typescript:S6550`](typescript_S6550.md) | All enum members should be literals | CODE_SMELL | MAJOR |
| [`typescript:S6551`](typescript_S6551.md) | Objects and classes converted or coerced to strings should define a "toString()" method | CODE_SMELL | MINOR |
| [`typescript:S6557`](typescript_S6557.md) | Ends of strings should be checked with "startsWith()" and "endsWith()" | CODE_SMELL | MAJOR |
| [`typescript:S6564`](typescript_S6564.md) | Redundant type aliases should not be used | CODE_SMELL | MAJOR |
| [`typescript:S6565`](typescript_S6565.md) | Prefer the return type "this" in fluent interfaces | CODE_SMELL | MINOR |
| [`typescript:S6568`](typescript_S6568.md) | Non-null assertions should not be used misleadingly | CODE_SMELL | MINOR |
| [`typescript:S6569`](typescript_S6569.md) | Unnecessary type constraints should be removed | CODE_SMELL | MAJOR |
| [`typescript:S6571`](typescript_S6571.md) | Type constituents of unions and intersections should not be redundant | CODE_SMELL | MINOR |
| [`typescript:S6572`](typescript_S6572.md) | Enum member values should be either all initialized or none | CODE_SMELL | MAJOR |
| [`typescript:S6578`](typescript_S6578.md) | Enum values should be unique | CODE_SMELL | MAJOR |
| [`typescript:S6582`](typescript_S6582.md) | Optional chaining should be preferred | CODE_SMELL | MAJOR |
| [`typescript:S6583`](typescript_S6583.md) | Enum members should not mix value types | CODE_SMELL | MAJOR |
| [`typescript:S6590`](typescript_S6590.md) | "as const" assertions should be preferred | CODE_SMELL | MAJOR |
| [`typescript:S6594`](typescript_S6594.md) | "RegExp.exec()" should be preferred over "String.match()" | CODE_SMELL | MINOR |
| [`typescript:S6598`](typescript_S6598.md) | Function types should be preferred | CODE_SMELL | MINOR |
| [`typescript:S6606`](typescript_S6606.md) | Nullish coalescing should be preferred | CODE_SMELL | MINOR |
| [`typescript:S6627`](typescript_S6627.md) | Users should not use internal APIs | CODE_SMELL | MAJOR |
| [`typescript:S6635`](typescript_S6635.md) | Constructors should not return values | CODE_SMELL | MINOR |
| [`typescript:S6637`](typescript_S6637.md) | Unnecessary calls to ".bind()" should not be used | CODE_SMELL | MINOR |
| [`typescript:S6638`](typescript_S6638.md) | Binary expressions should not always return the same value | BUG | MAJOR |
| [`typescript:S6643`](typescript_S6643.md) | Prototypes of builtin objects should not be modified | CODE_SMELL | MAJOR |
| [`typescript:S6644`](typescript_S6644.md) | Ternary operator should not be used instead of simpler alternatives | CODE_SMELL | MINOR |
| [`typescript:S6647`](typescript_S6647.md) | Unnecessary constructors should be removed | CODE_SMELL | MINOR |
| [`typescript:S6650`](typescript_S6650.md) | Renaming import, export, and destructuring assignments should not be to the same name | CODE_SMELL | MINOR |
| [`typescript:S6653`](typescript_S6653.md) | Use Object.hasOwn static method instead of hasOwnProperty | CODE_SMELL | MINOR |
| [`typescript:S6654`](typescript_S6654.md) | __proto__ property should not be used | CODE_SMELL | MINOR |
| [`typescript:S6657`](typescript_S6657.md) | Octal escape sequences should not be used | CODE_SMELL | MAJOR |
| [`typescript:S6660`](typescript_S6660.md) | If statements should not be the only statement in else blocks | CODE_SMELL | MAJOR |
| [`typescript:S6661`](typescript_S6661.md) | Object spread syntax should be used instead of "Object.assign" | CODE_SMELL | MAJOR |
| [`typescript:S6666`](typescript_S6666.md) | Spread syntax should be used instead of "apply()" | CODE_SMELL | MAJOR |
| [`typescript:S6671`](typescript_S6671.md) | Literals should not be used for promise rejection | CODE_SMELL | MAJOR |
| [`typescript:S6676`](typescript_S6676.md) | Calls to ".call()" and ".apply()" methods should not be redundant | CODE_SMELL | MAJOR |
| [`typescript:S6679`](typescript_S6679.md) | "Number.isNaN()" should be used to check for "NaN" value | CODE_SMELL | MAJOR |
| [`typescript:S6746`](typescript_S6746.md) | In React "this.state" should not be mutated directly | CODE_SMELL | MAJOR |
| [`typescript:S6747`](typescript_S6747.md) | JSX elements should not use unknown properties and attributes | CODE_SMELL | MAJOR |
| [`typescript:S6748`](typescript_S6748.md) | React "children" should not be passed as prop | CODE_SMELL | MAJOR |
| [`typescript:S6749`](typescript_S6749.md) | Redundant JSX fragments should be removed | CODE_SMELL | MINOR |
| [`typescript:S6750`](typescript_S6750.md) | The return value of "ReactDOM.render" should not be used | CODE_SMELL | MAJOR |
| [`typescript:S6754`](typescript_S6754.md) | The return value of "useState" should be destructured and named symmetrically | CODE_SMELL | MINOR |
| [`typescript:S6756`](typescript_S6756.md) | "setState" should use a callback when referencing the previous state | BUG | MAJOR |
| [`typescript:S6757`](typescript_S6757.md) | "this" should not be used in functional components | BUG | MAJOR |
| [`typescript:S6759`](typescript_S6759.md) | React props should be read-only | CODE_SMELL | MINOR |
| [`typescript:S6761`](typescript_S6761.md) | "children" and "dangerouslySetInnerHTML" should not be used together | BUG | MAJOR |
| [`typescript:S6763`](typescript_S6763.md) | "shouldComponentUpdate" should not be defined when extending "React.PureComponent" | CODE_SMELL | MAJOR |
| [`typescript:S6766`](typescript_S6766.md) | JSX special characters should be escaped | CODE_SMELL | MAJOR |
| [`typescript:S6767`](typescript_S6767.md) | Unused React typed props should be removed | CODE_SMELL | MINOR |
| [`typescript:S6770`](typescript_S6770.md) | User-defined JSX components should use Pascal case | CODE_SMELL | MINOR |
| [`typescript:S6772`](typescript_S6772.md) | Spacing between inline elements should be explicit | CODE_SMELL | MAJOR |
| [`typescript:S6775`](typescript_S6775.md) | All "defaultProps" should have non-required PropTypes | CODE_SMELL | MINOR |
| [`typescript:S6788`](typescript_S6788.md) | React's "findDOMNode" should not be used | CODE_SMELL | MAJOR |
| [`typescript:S6789`](typescript_S6789.md) | React's "isMounted" should not be used | CODE_SMELL | MAJOR |
| [`typescript:S6790`](typescript_S6790.md) | String references should not be used | CODE_SMELL | MAJOR |
| [`typescript:S6791`](typescript_S6791.md) | React legacy lifecycle methods should not be used | CODE_SMELL | MAJOR |
| [`typescript:S6793`](typescript_S6793.md) | ARIA properties in DOM elements should have valid values | CODE_SMELL | MAJOR |
| [`typescript:S6807`](typescript_S6807.md) | DOM elements with ARIA roles should have the required properties | CODE_SMELL | MAJOR |
| [`typescript:S6811`](typescript_S6811.md) | DOM elements with ARIA role should only have supported properties | CODE_SMELL | MAJOR |
| [`typescript:S6819`](typescript_S6819.md) | Prefer tag over ARIA role | CODE_SMELL | MAJOR |
| [`typescript:S6821`](typescript_S6821.md) | DOM elements with ARIA roles should have a valid non-abstract role | CODE_SMELL | MAJOR |
| [`typescript:S6822`](typescript_S6822.md) | No redundant ARIA role | CODE_SMELL | MAJOR |
| [`typescript:S6823`](typescript_S6823.md) | DOM elements with the `aria-activedescendant` property should be accessible via the tab key | CODE_SMELL | MAJOR |
| [`typescript:S6824`](typescript_S6824.md) | No ARIA role or property for unsupported DOM elements | CODE_SMELL | MAJOR |
| [`typescript:S6825`](typescript_S6825.md) | Focusable elements should not have "aria-hidden" attribute | CODE_SMELL | MAJOR |
| [`typescript:S6827`](typescript_S6827.md) | Anchors should contain accessible content | CODE_SMELL | MINOR |
| [`typescript:S6836`](typescript_S6836.md) | "case" and "default" clauses should not contain lexical declarations | CODE_SMELL | MAJOR |
| [`typescript:S6840`](typescript_S6840.md) | DOM elements should use the "autocomplete" attribute correctly | CODE_SMELL | MAJOR |
| [`typescript:S6841`](typescript_S6841.md) | "tabIndex" values should be 0 or -1 | CODE_SMELL | MAJOR |
| [`typescript:S6842`](typescript_S6842.md) | Non-interactive DOM elements should not have interactive ARIA roles | CODE_SMELL | MAJOR |
| [`typescript:S6843`](typescript_S6843.md) | Interactive DOM elements should not have non-interactive ARIA roles | CODE_SMELL | MAJOR |
| [`typescript:S6844`](typescript_S6844.md) | Anchor tags should not be used as buttons | CODE_SMELL | MAJOR |
| [`typescript:S6845`](typescript_S6845.md) | Non-interactive DOM elements should not have the `tabIndex` property | CODE_SMELL | MAJOR |
| [`typescript:S6846`](typescript_S6846.md) | DOM elements should not use the "accesskey" property | CODE_SMELL | MAJOR |
| [`typescript:S6847`](typescript_S6847.md) | Non-interactive elements shouldn't have event handlers | CODE_SMELL | MAJOR |
| [`typescript:S6848`](typescript_S6848.md) | Non-interactive DOM elements should not have an interactive handler | CODE_SMELL | MAJOR |
| [`typescript:S6850`](typescript_S6850.md) | Heading elements should have accessible content | CODE_SMELL | MAJOR |
| [`typescript:S6851`](typescript_S6851.md) | Images should have a non-redundant alternate description | CODE_SMELL | MAJOR |
| [`typescript:S6852`](typescript_S6852.md) | Elements with an interactive role should support focus | CODE_SMELL | MAJOR |
| [`typescript:S6853`](typescript_S6853.md) | Label elements should have a text label and an associated control | CODE_SMELL | MAJOR |
| [`typescript:S6859`](typescript_S6859.md) | Imports should not use absolute paths | CODE_SMELL | CRITICAL |
| [`typescript:S6861`](typescript_S6861.md) | Mutable variables should not be exported | CODE_SMELL | CRITICAL |
| [`typescript:S6957`](typescript_S6957.md) | Deprecated React APIs should not be used | CODE_SMELL | MINOR |
| [`typescript:S6958`](typescript_S6958.md) | Literals should not be used as functions | BUG | CRITICAL |
| [`typescript:S6959`](typescript_S6959.md) | "Array.reduce()" calls should include an initial value | BUG | MAJOR |
| [`typescript:S7059`](typescript_S7059.md) | Constructors should not contain asynchronous operations | CODE_SMELL | CRITICAL |
| [`typescript:S7060`](typescript_S7060.md) | Module should not import itself | CODE_SMELL | MAJOR |
| [`typescript:S7639`](typescript_S7639.md) | Wallet phrases should not be hard-coded | VULNERABILITY | BLOCKER |
| [`typescript:S7641`](typescript_S7641.md) | Angular lifecycle methods should be used in the correct context | CODE_SMELL | BLOCKER |
| [`typescript:S7647`](typescript_S7647.md) | Empty Angular lifecycle methods should be removed | CODE_SMELL | BLOCKER |
| [`typescript:S7648`](typescript_S7648.md) | Components, Directives, and Pipes should use standalone architecture | CODE_SMELL | BLOCKER |
| [`typescript:S7649`](typescript_S7649.md) | Input bindings should not be aliased | CODE_SMELL | BLOCKER |
| [`typescript:S7650`](typescript_S7650.md) | Components and directives should not use the "inputs" metadata property | CODE_SMELL | BLOCKER |
| [`typescript:S7651`](typescript_S7651.md) | Output bindings should not be named as standard DOM events | CODE_SMELL | BLOCKER |
| [`typescript:S7652`](typescript_S7652.md) | Output bindings should not be named "on" or prefixed with "on" | CODE_SMELL | BLOCKER |
| [`typescript:S7653`](typescript_S7653.md) | Output bindings should not be aliased | CODE_SMELL | BLOCKER |
| [`typescript:S7654`](typescript_S7654.md) | The "outputs" metadata property should not be used in Angular components and directives | CODE_SMELL | BLOCKER |
| [`typescript:S7655`](typescript_S7655.md) | Angular classes should implement lifecycle interfaces for their lifecycle methods | CODE_SMELL | BLOCKER |
| [`typescript:S7656`](typescript_S7656.md) | Angular Pipes should implement PipeTransform interface | CODE_SMELL | BLOCKER |
| [`typescript:S7718`](typescript_S7718.md) | Error parameters in catch clauses should follow a consistent naming convention | CODE_SMELL | MINOR |
| [`typescript:S7719`](typescript_S7719.md) | Date objects should be cloned directly without calling "getTime()" | CODE_SMELL | MINOR |
| [`typescript:S7720`](typescript_S7720.md) | Ternary expressions in array spreads should use consistent types | CODE_SMELL | MINOR |
| [`typescript:S7721`](typescript_S7721.md) | Functions should be moved to the highest possible scope | CODE_SMELL | MAJOR |
| [`typescript:S7722`](typescript_S7722.md) | Built-in error objects should have meaningful messages | CODE_SMELL | MINOR |
| [`typescript:S7723`](typescript_S7723.md) | Built-in constructors should be called consistently with or without "new" | CODE_SMELL | MINOR |
| [`typescript:S7724`](typescript_S7724.md) | ESLint disable comments should specify which rules to disable | CODE_SMELL | MAJOR |
| [`typescript:S7725`](typescript_S7725.md) | Getters and setters should not recursively access the same property | BUG | CRITICAL |
| [`typescript:S7726`](typescript_S7726.md) | Default exports should be named | CODE_SMELL | MINOR |
| [`typescript:S7727`](typescript_S7727.md) | Function references should not be passed directly to iterator methods | BUG | MAJOR |
| [`typescript:S7728`](typescript_S7728.md) | Use "for...of" loops instead of "forEach" method calls | CODE_SMELL | MINOR |
| [`typescript:S7729`](typescript_S7729.md) | Array method callbacks should not use the "thisArg" parameter | CODE_SMELL | MINOR |
| [`typescript:S7730`](typescript_S7730.md) | Member access from await expressions should use destructuring or intermediate variables | CODE_SMELL | MINOR |
| [`typescript:S7731`](typescript_S7731.md) | Traditional for loops should be replaced with for-of loops | CODE_SMELL | MINOR |
| [`typescript:S7732`](typescript_S7732.md) | "instanceof" should not be used with built-in objects | CODE_SMELL | MINOR |
| [`typescript:S7733`](typescript_S7733.md) | HTTP GET and HEAD requests should not include a request body | BUG | MINOR |
| [`typescript:S7734`](typescript_S7734.md) | Default imports and exports should use the dedicated syntax | CODE_SMELL | MINOR |
| [`typescript:S7735`](typescript_S7735.md) | Negated conditions should be avoided when an else clause is present | CODE_SMELL | MINOR |
| [`typescript:S7736`](typescript_S7736.md) | Negated expressions should not be used in equality checks | BUG | MINOR |
| [`typescript:S7737`](typescript_S7737.md) | Objects should not be used as default parameters | CODE_SMELL | MINOR |
| [`typescript:S7738`](typescript_S7738.md) | Single-element arrays should not be passed to Promise methods | CODE_SMELL | MINOR |
| [`typescript:S7739`](typescript_S7739.md) | Objects should not have a "then" property | BUG | MAJOR |
| [`typescript:S7740`](typescript_S7740.md) | Variables should not be assigned the value of "this" | CODE_SMELL | MAJOR |
| [`typescript:S7741`](typescript_S7741.md) | "typeof" should not be used to check for "undefined" | CODE_SMELL | MINOR |
| [`typescript:S7742`](typescript_S7742.md) | Polyfills should not be used when native support is available in target environments | CODE_SMELL | MINOR |
| [`typescript:S7743`](typescript_S7743.md) | Immediately invoked arrow functions with parenthesized expressions should be avoided | CODE_SMELL | MINOR |
| [`typescript:S7744`](typescript_S7744.md) | Unnecessary fallback objects should not be used when spreading in object literals | CODE_SMELL | MINOR |
| [`typescript:S7745`](typescript_S7745.md) | Array length checks should not be used before "some()" and "every()" calls | CODE_SMELL | MINOR |
| [`typescript:S7746`](typescript_S7746.md) | Promise.resolve() and Promise.reject() should not be used in async functions or promise callbacks | CODE_SMELL | MAJOR |
| [`typescript:S7747`](typescript_S7747.md) | Spread syntax should not be used unnecessarily | CODE_SMELL | MINOR |
| [`typescript:S7748`](typescript_S7748.md) | Number literals should not have unnecessary decimal points or trailing zeros | CODE_SMELL | MINOR |
| [`typescript:S7749`](typescript_S7749.md) | Numeric literals should use consistent digit grouping with separators | CODE_SMELL | MINOR |
| [`typescript:S7750`](typescript_S7750.md) | Array methods ".find()" and ".findLast()" should be preferred over ".filter()" for single element retrieval | CODE_SMELL | MINOR |
| [`typescript:S7751`](typescript_S7751.md) | Array flattening should use the native "flat()" method | CODE_SMELL | MINOR |
| [`typescript:S7752`](typescript_S7752.md) | Array methods ".map().flat()" should be replaced with ".flatMap()" | CODE_SMELL | MINOR |
| [`typescript:S7753`](typescript_S7753.md) | "indexOf()" and "lastIndexOf()" should be used instead of "findIndex()" and "findLastIndex()" for simple equality searches | CODE_SMELL | MINOR |
| [`typescript:S7754`](typescript_S7754.md) | Use ".some()" instead of ".filter().length" checks or ".find()" for existence testing | CODE_SMELL | MINOR |
| [`typescript:S7755`](typescript_S7755.md) | Complex index access patterns should be replaced with ".at()" method | CODE_SMELL | MINOR |
| [`typescript:S7756`](typescript_S7756.md) | Modern Blob methods should be used instead of FileReader | CODE_SMELL | MINOR |
| [`typescript:S7757`](typescript_S7757.md) | Class properties should be declared as fields rather than assigned in constructors | CODE_SMELL | MINOR |
| [`typescript:S7758`](typescript_S7758.md) | Unicode-aware string methods should be used for proper character handling | CODE_SMELL | MINOR |
| [`typescript:S7759`](typescript_S7759.md) | Use "Date.now()" instead of creating Date objects to get current timestamp | CODE_SMELL | MINOR |
| [`typescript:S7760`](typescript_S7760.md) | Default parameters should be used instead of reassigning parameters with literal fallback values | CODE_SMELL | MAJOR |
| [`typescript:S7761`](typescript_S7761.md) | Data attributes should be accessed using ".dataset" | CODE_SMELL | MAJOR |
| [`typescript:S7762`](typescript_S7762.md) | DOM nodes should be removed using "remove()" instead of "removeChild()" | CODE_SMELL | MAJOR |
| [`typescript:S7763`](typescript_S7763.md) | Re-exports should use "export...from" syntax | CODE_SMELL | MINOR |
| [`typescript:S7764`](typescript_S7764.md) | Use "globalThis" instead of "window", "self", or "global" | CODE_SMELL | MINOR |
| [`typescript:S7765`](typescript_S7765.md) | Existence checks should use ".includes()" instead of ".indexOf()" or ".lastIndexOf()" | CODE_SMELL | MINOR |
| [`typescript:S7766`](typescript_S7766.md) | Ternary expressions should be replaced with "Math.min()" or "Math.max()" for simple comparisons | CODE_SMELL | MINOR |
| [`typescript:S7767`](typescript_S7767.md) | Bitwise operators should not be used to truncate numbers | CODE_SMELL | MAJOR |
| [`typescript:S7768`](typescript_S7768.md) | Modern DOM manipulation methods should be used instead of legacy alternatives | CODE_SMELL | MAJOR |
| [`typescript:S7769`](typescript_S7769.md) | Modern Math APIs should be used instead of legacy mathematical expressions | CODE_SMELL | MINOR |
| [`typescript:S7770`](typescript_S7770.md) | Wrapper functions around built-in type conversion functions should be avoided | CODE_SMELL | MINOR |
| [`typescript:S7771`](typescript_S7771.md) | Negative indices should be used instead of length calculations | CODE_SMELL | MINOR |
| [`typescript:S7772`](typescript_S7772.md) | Node.js built-in modules should be imported using the "node:" protocol | CODE_SMELL | MINOR |
| [`typescript:S7773`](typescript_S7773.md) | Number static methods and properties should be preferred over global equivalents | CODE_SMELL | MINOR |
| [`typescript:S7774`](typescript_S7774.md) | Methods should be accessed from prototypes, not instances | CODE_SMELL | MAJOR |
| [`typescript:S7775`](typescript_S7775.md) | Use "RegExp.test()" instead of "String.match()" or "RegExp.exec()" when only checking for pattern existence | CODE_SMELL | MAJOR |
| [`typescript:S7776`](typescript_S7776.md) | Arrays used only for existence checks should be Sets | CODE_SMELL | MINOR |
| [`typescript:S7777`](typescript_S7777.md) | Set size should be accessed directly instead of converting to array first | CODE_SMELL | MINOR |
| [`typescript:S7778`](typescript_S7778.md) | Multiple consecutive calls to methods that accept multiple arguments should be combined | CODE_SMELL | MINOR |
| [`typescript:S7780`](typescript_S7780.md) | String literals with escaped backslashes should use `String.raw` template literals | CODE_SMELL | MINOR |
| [`typescript:S7781`](typescript_S7781.md) | Strings should use "replaceAll()" instead of "replace()" with global regex | CODE_SMELL | MINOR |
| [`typescript:S7783`](typescript_S7783.md) | "trimLeft()" and "trimRight()" should be replaced with "trimStart()" and "trimEnd()" | CODE_SMELL | CRITICAL |
| [`typescript:S7784`](typescript_S7784.md) | "structuredClone()" should be used instead of other deep cloning methods | CODE_SMELL | MINOR |
| [`typescript:S7785`](typescript_S7785.md) | Top-level await should be preferred over wrapped async operations | CODE_SMELL | MAJOR |
| [`typescript:S7786`](typescript_S7786.md) | Generic "Error" should be "TypeError" when thrown after type checking | CODE_SMELL | MINOR |
| [`typescript:S7787`](typescript_S7787.md) | Import and export statements should not have empty specifier lists | CODE_SMELL | MINOR |
| [`typescript:S7790`](typescript_S7790.md) | Templates should not be constructed dynamically | VULNERABILITY | MAJOR |
| [`typescript:S8441`](typescript_S8441.md) | Static Assets should not serve session cookies | VULNERABILITY | MINOR |
| [`typescript:S8479`](typescript_S8479.md) | DOMPurify configuration should not be bypassable | VULNERABILITY | MINOR |
| [`typescript:S878`](typescript_S878.md) | Comma operator should not be used | CODE_SMELL | MAJOR |
| [`typescript:S881`](typescript_S881.md) | Increment (++) and decrement (--) operators should not be used in a method call or mixed with other operators in an expression | CODE_SMELL | MAJOR |
| [`typescript:S888`](typescript_S888.md) | Equality operators should not be used in "for" loop termination conditions | CODE_SMELL | CRITICAL |
| [`typescript:S905`](typescript_S905.md) | Non-empty statements should change control flow or have at least one side-effect | BUG | MAJOR |
| [`typescript:S909`](typescript_S909.md) | "continue" should not be used | CODE_SMELL | MINOR |
