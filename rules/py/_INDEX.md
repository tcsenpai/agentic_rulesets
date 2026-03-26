# SonarCloud Rules: Python (py)

Total: 452 rules

| Key | Name | Type | Severity |
|-----|------|------|----------|
| [`python:BackticksUsage`](python_BackticksUsage.md) | Backticks should not be used | CODE_SMELL | BLOCKER |
| [`python:ClassComplexity`](python_ClassComplexity.md) | Cyclomatic Complexity of classes should not be too high | CODE_SMELL | CRITICAL |
| [`python:ExecStatementUsage`](python_ExecStatementUsage.md) | The "exec" statement should not be used | CODE_SMELL | BLOCKER |
| [`python:FileComplexity`](python_FileComplexity.md) | Files should not be too complex | CODE_SMELL | MAJOR |
| [`python:FunctionComplexity`](python_FunctionComplexity.md) | Cyclomatic Complexity of functions should not be too high | CODE_SMELL | CRITICAL |
| [`python:InequalityUsage`](python_InequalityUsage.md) | "<>" should not be used to test inequality | CODE_SMELL | MAJOR |
| [`python:LineLength`](python_LineLength.md) | Lines should not be too long | CODE_SMELL | MAJOR |
| [`python:LongIntegerWithLowercaseSuffixUsage`](python_LongIntegerWithLowercaseSuffixUsage.md) | Long suffix "L" should be upper case | CODE_SMELL | MINOR |
| [`python:NoSonar`](python_NoSonar.md) | Track uses of "NOSONAR" comments | CODE_SMELL | MAJOR |
| [`python:OneStatementPerLine`](python_OneStatementPerLine.md) | Statements should be on separate lines | CODE_SMELL | MAJOR |
| [`python:ParsingError`](python_ParsingError.md) | Python parser failure | CODE_SMELL | MAJOR |
| [`python:PreIncrementDecrement`](python_PreIncrementDecrement.md) | Increment and decrement operators should not be used | BUG | MAJOR |
| [`python:PrintStatementUsage`](python_PrintStatementUsage.md) | The "print" statement should not be used | CODE_SMELL | MAJOR |
| [`python:S100`](python_S100.md) | Method names should comply with a naming convention | CODE_SMELL | MINOR |
| [`python:S101`](python_S101.md) | Class names should comply with a naming convention | CODE_SMELL | MINOR |
| [`python:S104`](python_S104.md) | Files should not have too many lines of code | CODE_SMELL | MAJOR |
| [`python:S1045`](python_S1045.md) | All "except" blocks should be able to catch exceptions | BUG | MAJOR |
| [`python:S1066`](python_S1066.md) | Mergeable "if" statements should be combined | CODE_SMELL | MAJOR |
| [`python:S107`](python_S107.md) | Functions, methods and lambdas should not have too many parameters | CODE_SMELL | MAJOR |
| [`python:S108`](python_S108.md) | Nested blocks of code should not be left empty | CODE_SMELL | MAJOR |
| [`python:S1110`](python_S1110.md) | Redundant pairs of parentheses should be removed | CODE_SMELL | MAJOR |
| [`python:S112`](python_S112.md) | "Exception" and "BaseException" should not be raised | CODE_SMELL | MAJOR |
| [`python:S1128`](python_S1128.md) | Unnecessary imports should be removed | CODE_SMELL | MINOR |
| [`python:S113`](python_S113.md) | Files should end with a newline | CODE_SMELL | MINOR |
| [`python:S1131`](python_S1131.md) | Lines should not end with trailing whitespaces | CODE_SMELL | MINOR |
| [`python:S1134`](python_S1134.md) | Track uses of "FIXME" tags | CODE_SMELL | MAJOR |
| [`python:S1135`](python_S1135.md) | Track uses of "TODO" tags | CODE_SMELL | INFO |
| [`python:S1142`](python_S1142.md) | Functions should not contain too many return statements | CODE_SMELL | MAJOR |
| [`python:S1143`](python_S1143.md) | Break, continue and return statements should not occur in "finally" blocks | BUG | CRITICAL |
| [`python:S1144`](python_S1144.md) | Unused class-private methods should be removed | CODE_SMELL | MAJOR |
| [`python:S116`](python_S116.md) | Field names should comply with a naming convention | CODE_SMELL | MINOR |
| [`python:S117`](python_S117.md) | Local variable and function parameter names should comply with a naming convention | CODE_SMELL | MINOR |
| [`python:S1172`](python_S1172.md) | Unused function parameters should be removed | CODE_SMELL | MAJOR |
| [`python:S1186`](python_S1186.md) | Functions and methods should not be empty | CODE_SMELL | CRITICAL |
| [`python:S1192`](python_S1192.md) | String literals should not be duplicated | CODE_SMELL | CRITICAL |
| [`python:S1226`](python_S1226.md) | Function parameters initial values should not be ignored | BUG | MINOR |
| [`python:S1244`](python_S1244.md) | Floating point numbers should not be tested for equality | BUG | MAJOR |
| [`python:S125`](python_S125.md) | Sections of code should not be commented out | CODE_SMELL | MAJOR |
| [`python:S1309`](python_S1309.md) | Track uses of noqa comments | CODE_SMELL | INFO |
| [`python:S1313`](python_S1313.md) | Using hardcoded IP addresses is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`python:S134`](python_S134.md) | Control flow statements "if", "for", "while", "try" and "with" should not be nested too deeply | CODE_SMELL | CRITICAL |
| [`python:S138`](python_S138.md) | Functions should not have too many lines of code | CODE_SMELL | MAJOR |
| [`python:S139`](python_S139.md) | Comments should not be located at the end of lines of code | CODE_SMELL | MINOR |
| [`python:S1451`](python_S1451.md) | Track lack of copyright and license headers | CODE_SMELL | BLOCKER |
| [`python:S1481`](python_S1481.md) | Unused local variables should be removed | CODE_SMELL | MINOR |
| [`python:S1515`](python_S1515.md) | Functions and lambdas should not reference variables defined in enclosing loops | CODE_SMELL | MAJOR |
| [`python:S1523`](python_S1523.md) | Dynamically executing code is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S1542`](python_S1542.md) | Function names should comply with a naming convention | CODE_SMELL | MAJOR |
| [`python:S1578`](python_S1578.md) | Module names should comply with a naming convention | CODE_SMELL | MINOR |
| [`python:S1607`](python_S1607.md) | A reason should be provided when skipping a test | CODE_SMELL | MAJOR |
| [`python:S1656`](python_S1656.md) | Variables should not be self-assigned | BUG | MAJOR |
| [`python:S1700`](python_S1700.md) | A field should not duplicate the name of its containing class | CODE_SMELL | MAJOR |
| [`python:S1707`](python_S1707.md) | Track "TODO" and "FIXME" comments that do not contain a reference to a person | CODE_SMELL | MINOR |
| [`python:S1716`](python_S1716.md) | "break" and "continue" should not be used outside a loop | BUG | CRITICAL |
| [`python:S1717`](python_S1717.md) | "\" should only be used as an escape character outside of raw strings | BUG | MAJOR |
| [`python:S1720`](python_S1720.md) | Docstrings should be defined | CODE_SMELL | MAJOR |
| [`python:S1721`](python_S1721.md) | Parentheses should not be used after certain keywords | CODE_SMELL | MINOR |
| [`python:S1722`](python_S1722.md) | New-style classes should be used | CODE_SMELL | MINOR |
| [`python:S1751`](python_S1751.md) | Loops with at most one iteration should be refactored | BUG | MAJOR |
| [`python:S1763`](python_S1763.md) | All code should be reachable | BUG | MAJOR |
| [`python:S1764`](python_S1764.md) | Identical expressions should not be used on both sides of a binary operator | BUG | MAJOR |
| [`python:S1845`](python_S1845.md) | Methods and field names should not differ only by capitalization | CODE_SMELL | BLOCKER |
| [`python:S1854`](python_S1854.md) | Unused assignments should be removed | CODE_SMELL | MAJOR |
| [`python:S1862`](python_S1862.md) | Related "if/else if" statements should not have the same condition | BUG | MAJOR |
| [`python:S1871`](python_S1871.md) | Two branches in a conditional structure should not have exactly the same implementation | CODE_SMELL | MAJOR |
| [`python:S1940`](python_S1940.md) | Boolean checks should not be inverted | CODE_SMELL | MINOR |
| [`python:S2053`](python_S2053.md) | Password hashing functions should use an unpredictable salt | VULNERABILITY | CRITICAL |
| [`python:S2068`](python_S2068.md) | Credentials should not be hard-coded | VULNERABILITY | MAJOR |
| [`python:S2077`](python_S2077.md) | Formatting SQL queries is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`python:S2092`](python_S2092.md) | Creating cookies without the "secure" flag is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`python:S2115`](python_S2115.md) | A secure password should be used when connecting to a database | VULNERABILITY | BLOCKER |
| [`python:S2159`](python_S2159.md) | Unnecessary equality checks should not be made | BUG | BLOCKER |
| [`python:S2190`](python_S2190.md) | Recursion should not be infinite | BUG | BLOCKER |
| [`python:S2201`](python_S2201.md) | Return values from functions without side effects should not be ignored | BUG | MAJOR |
| [`python:S2208`](python_S2208.md) | Wildcard imports should not be used | CODE_SMELL | CRITICAL |
| [`python:S2245`](python_S2245.md) | Using pseudorandom number generators (PRNGs) is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S2257`](python_S2257.md) | Using non-standard cryptographic algorithms is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S2275`](python_S2275.md) | String formatting should not lead to runtime errors | BUG | BLOCKER |
| [`python:S2325`](python_S2325.md) | Methods and properties that don't access instance data should be static | CODE_SMELL | MINOR |
| [`python:S2612`](python_S2612.md) | File permissions should not be set to world-accessible values | VULNERABILITY | MAJOR |
| [`python:S2638`](python_S2638.md) | Method overrides should not change contracts | CODE_SMELL | CRITICAL |
| [`python:S2710`](python_S2710.md) | The first argument to class methods should follow the naming convention | CODE_SMELL | CRITICAL |
| [`python:S2711`](python_S2711.md) | "yield" and "return" should not be used outside functions | BUG | BLOCKER |
| [`python:S2712`](python_S2712.md) | "return" with a value should not be used in a generator function | BUG | BLOCKER |
| [`python:S2733`](python_S2733.md) | "__exit__" should accept type, value, and traceback arguments | BUG | BLOCKER |
| [`python:S2734`](python_S2734.md) | "__init__" should not return a value | BUG | BLOCKER |
| [`python:S2737`](python_S2737.md) | "except" clauses should do more than raise the same issue | CODE_SMELL | MINOR |
| [`python:S2755`](python_S2755.md) | XML parsers should not be vulnerable to XXE attacks | VULNERABILITY | BLOCKER |
| [`python:S2757`](python_S2757.md) | Non-existent operators like "=+" should not be used | BUG | MAJOR |
| [`python:S2761`](python_S2761.md) | Doubled prefix operators "not" and "~" should not be used | CODE_SMELL | MAJOR |
| [`python:S2772`](python_S2772.md) | "pass" should not be used needlessly | CODE_SMELL | MINOR |
| [`python:S2823`](python_S2823.md) | Only strings should be listed in "__all__" | BUG | BLOCKER |
| [`python:S2836`](python_S2836.md) | Loops without "break" should not have "else" clauses | CODE_SMELL | MAJOR |
| [`python:S2876`](python_S2876.md) | "__iter__" should return an iterator | BUG | BLOCKER |
| [`python:S3329`](python_S3329.md) | Cipher Block Chaining IVs should be unpredictable | VULNERABILITY | CRITICAL |
| [`python:S3330`](python_S3330.md) | Creating cookies without the "HttpOnly" flag is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`python:S3358`](python_S3358.md) | Conditional expressions should not be nested | CODE_SMELL | MAJOR |
| [`python:S3403`](python_S3403.md) | Identity operators should not be used with dissimilar types | BUG | BLOCKER |
| [`python:S3457`](python_S3457.md) | String formatting should be used correctly | CODE_SMELL | MAJOR |
| [`python:S3516`](python_S3516.md) | Functions returns should not be invariant | CODE_SMELL | BLOCKER |
| [`python:S3626`](python_S3626.md) | Jump statements should not be redundant | CODE_SMELL | MINOR |
| [`python:S3699`](python_S3699.md) | The output of functions that don't return anything should not be used | BUG | MAJOR |
| [`python:S3752`](python_S3752.md) | Allowing both safe and unsafe HTTP methods is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`python:S3776`](python_S3776.md) | Cognitive Complexity of functions should not be too high | CODE_SMELL | CRITICAL |
| [`python:S3801`](python_S3801.md) | Functions should use "return" consistently | CODE_SMELL | MAJOR |
| [`python:S3827`](python_S3827.md) | Variables, classes and functions should be defined before being used | BUG | BLOCKER |
| [`python:S3862`](python_S3862.md) | Iterable unpacking, "for-in" loops and "yield from" should use an Iterable object | BUG | BLOCKER |
| [`python:S3923`](python_S3923.md) | All branches in a conditional structure should not have exactly the same implementation | BUG | MAJOR |
| [`python:S3981`](python_S3981.md) | Collection sizes and array length comparisons should make sense | BUG | MAJOR |
| [`python:S3984`](python_S3984.md) | Exceptions should not be created without being raised | BUG | MAJOR |
| [`python:S3985`](python_S3985.md) | Unused private nested classes should be removed | CODE_SMELL | MAJOR |
| [`python:S4143`](python_S4143.md) | Collection content should not be replaced unconditionally | BUG | MAJOR |
| [`python:S4144`](python_S4144.md) | Functions and methods should not have identical implementations | CODE_SMELL | MAJOR |
| [`python:S4423`](python_S4423.md) | Weak SSL/TLS protocols should not be used | VULNERABILITY | CRITICAL |
| [`python:S4426`](python_S4426.md) | Cryptographic key generation should be based on strong parameters | VULNERABILITY | CRITICAL |
| [`python:S4433`](python_S4433.md) | LDAP connections should be authenticated | VULNERABILITY | CRITICAL |
| [`python:S4487`](python_S4487.md) | Unread "private" attributes should be removed | CODE_SMELL | CRITICAL |
| [`python:S4502`](python_S4502.md) | Disabling CSRF protections is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S4507`](python_S4507.md) | Delivering code in production with debug features activated is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`python:S4721`](python_S4721.md) | Using shell interpreter when executing OS commands is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`python:S4784`](python_S4784.md) | Using regular expressions is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S4787`](python_S4787.md) | Encrypting data is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S4790`](python_S4790.md) | Using weak hashing algorithms is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S4792`](python_S4792.md) | Configuring loggers is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S4823`](python_S4823.md) | Using command line arguments is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S4828`](python_S4828.md) | Signaling processes is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S4829`](python_S4829.md) | Reading the Standard Input is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S4830`](python_S4830.md) | Server certificates should be verified during SSL/TLS connections | VULNERABILITY | CRITICAL |
| [`python:S5042`](python_S5042.md) | Expanding archive files without controlling resource consumption is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S5122`](python_S5122.md) | Having a permissive Cross-Origin Resource Sharing policy is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`python:S5247`](python_S5247.md) | Disabling auto-escaping in template engines is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`python:S5300`](python_S5300.md) | Sending emails is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S5332`](python_S5332.md) | Using clear-text protocols is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S5344`](python_S5344.md) | Passwords should not be stored in plaintext or with a fast hashing algorithm | VULNERABILITY | CRITICAL |
| [`python:S5361`](python_S5361.md) | `str.replace` should be preferred to `re.sub` | CODE_SMELL | CRITICAL |
| [`python:S5439`](python_S5439.md) | HTML autoescape mechanism should not be globally disabled | VULNERABILITY | BLOCKER |
| [`python:S5443`](python_S5443.md) | Using publicly writable directories is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S5445`](python_S5445.md) | Insecure temporary file creation methods should not be used | VULNERABILITY | CRITICAL |
| [`python:S5527`](python_S5527.md) | Server hostnames should be verified during SSL/TLS connections | VULNERABILITY | CRITICAL |
| [`python:S5542`](python_S5542.md) | Encryption algorithms should be used with secure mode and padding scheme | VULNERABILITY | CRITICAL |
| [`python:S5547`](python_S5547.md) | Cipher algorithms should be robust | VULNERABILITY | CRITICAL |
| [`python:S5549`](python_S5549.md) | Function arguments should be passed only once | BUG | BLOCKER |
| [`python:S5603`](python_S5603.md) | Unused scope-limited definitions should be removed | CODE_SMELL | MAJOR |
| [`python:S5607`](python_S5607.md) | Operators should be used on compatible types | BUG | BLOCKER |
| [`python:S5632`](python_S5632.md) | Raised Exceptions must derive from BaseException | BUG | BLOCKER |
| [`python:S5642`](python_S5642.md) | "in" and "not in" operators should be used on objects supporting them | BUG | BLOCKER |
| [`python:S5644`](python_S5644.md) | Item operations should be done on objects supporting them | BUG | BLOCKER |
| [`python:S5655`](python_S5655.md) | Arguments given to functions should be of an expected type | CODE_SMELL | CRITICAL |
| [`python:S5659`](python_S5659.md) | JWT should be signed and verified | VULNERABILITY | CRITICAL |
| [`python:S5685`](python_S5685.md) | Walrus operator should not make code confusing | CODE_SMELL | MINOR |
| [`python:S5704`](python_S5704.md) | Bare "raise" statements should not be used in "finally" blocks | CODE_SMELL | CRITICAL |
| [`python:S5706`](python_S5706.md) | Special method "__exit__" should not re-raise the provided exception | CODE_SMELL | MAJOR |
| [`python:S5707`](python_S5707.md) | Exceptions' "__cause__" should be either an Exception or None | BUG | CRITICAL |
| [`python:S5708`](python_S5708.md) | Caught Exceptions must derive from BaseException | BUG | BLOCKER |
| [`python:S5709`](python_S5709.md) | Custom Exception classes should inherit from "Exception" or one of its subclasses | CODE_SMELL | CRITICAL |
| [`python:S5712`](python_S5712.md) | Some special methods should return "NotImplemented" instead of raising "NotImplementedError" | CODE_SMELL | CRITICAL |
| [`python:S5713`](python_S5713.md) | A subclass should not be in the same "except" statement as a parent class | CODE_SMELL | MINOR |
| [`python:S5714`](python_S5714.md) | Boolean expressions of exceptions should not be used in "except" statements | BUG | BLOCKER |
| [`python:S5717`](python_S5717.md) | Function parameters' default values should not be modified or assigned | CODE_SMELL | CRITICAL |
| [`python:S5719`](python_S5719.md) | Instance and class methods should have at least one positional parameter | BUG | BLOCKER |
| [`python:S5720`](python_S5720.md) | "self" should be the first argument to instance methods | CODE_SMELL | CRITICAL |
| [`python:S5722`](python_S5722.md) | Special methods should have an expected number of parameters | BUG | BLOCKER |
| [`python:S5724`](python_S5724.md) | Property getter, setter and deleter methods should have the expected number of parameters | BUG | BLOCKER |
| [`python:S5727`](python_S5727.md) | Comparison to None should not be constant | CODE_SMELL | CRITICAL |
| [`python:S5747`](python_S5747.md) | Bare "raise" statements should only be used in "except" blocks | CODE_SMELL | CRITICAL |
| [`python:S5754`](python_S5754.md) | "SystemExit" should be re-raised | CODE_SMELL | CRITICAL |
| [`python:S5756`](python_S5756.md) | Calls should not be made to non-callable values | BUG | BLOCKER |
| [`python:S5780`](python_S5780.md) | Expressions creating dictionaries should not have duplicate keys | CODE_SMELL | MAJOR |
| [`python:S5781`](python_S5781.md) | Expressions creating sets should not have duplicate values | CODE_SMELL | MAJOR |
| [`python:S5795`](python_S5795.md) | Identity comparisons should not be used with cached types | CODE_SMELL | MAJOR |
| [`python:S5796`](python_S5796.md) | New objects should not be created only to check their identity | BUG | MAJOR |
| [`python:S5797`](python_S5797.md) | Constants should not be used as conditions | CODE_SMELL | CRITICAL |
| [`python:S5799`](python_S5799.md) | Implicit string and byte concatenations should not be confusing | CODE_SMELL | MAJOR |
| [`python:S5806`](python_S5806.md) | Builtins should not be shadowed by local variables | CODE_SMELL | MAJOR |
| [`python:S5807`](python_S5807.md) | Only defined names should be listed in "__all__" | BUG | BLOCKER |
| [`python:S5828`](python_S5828.md) | The "open" builtin function should be called with a valid mode | BUG | BLOCKER |
| [`python:S5842`](python_S5842.md) | Repeated patterns in regular expressions should not match the empty string | BUG | MINOR |
| [`python:S5843`](python_S5843.md) | Regular expressions should not be too complicated | CODE_SMELL | MAJOR |
| [`python:S5845`](python_S5845.md) | Assertions comparing incompatible types should not be made | BUG | CRITICAL |
| [`python:S5850`](python_S5850.md) | Alternatives in regular expressions should be grouped when used with anchors | BUG | MAJOR |
| [`python:S5852`](python_S5852.md) | Using slow regular expressions is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S5855`](python_S5855.md) | Regex alternatives should not be redundant | BUG | MAJOR |
| [`python:S5856`](python_S5856.md) | Regular expressions should be syntactically valid | BUG | CRITICAL |
| [`python:S5857`](python_S5857.md) | Character classes should be preferred over reluctant quantifiers in regular expressions | CODE_SMELL | MINOR |
| [`python:S5860`](python_S5860.md) | Names of regular expressions named groups should be used | CODE_SMELL | MAJOR |
| [`python:S5864`](python_S5864.md) | Type checks shouldn't be confusing | CODE_SMELL | MAJOR |
| [`python:S5868`](python_S5868.md) | Unicode Grapheme Clusters should be avoided inside regex character classes | BUG | MAJOR |
| [`python:S5869`](python_S5869.md) | Character classes in regular expressions should not contain the same character twice | CODE_SMELL | MAJOR |
| [`python:S5886`](python_S5886.md) | Function return types should be consistent with their type hint | CODE_SMELL | MAJOR |
| [`python:S5890`](python_S5890.md) | Values assigned to variables should match their type annotations | CODE_SMELL | MAJOR |
| [`python:S5899`](python_S5899.md) | Test methods should be discoverable | CODE_SMELL | MAJOR |
| [`python:S5905`](python_S5905.md) | Assert should not be called on a tuple literal | BUG | BLOCKER |
| [`python:S5906`](python_S5906.md) | The most specific "unittest" assertion should be used | CODE_SMELL | MINOR |
| [`python:S5914`](python_S5914.md) | Assertions should not fail or succeed unconditionally | CODE_SMELL | MAJOR |
| [`python:S5915`](python_S5915.md) | Assertions should not be made at the end of blocks expecting an exception | BUG | CRITICAL |
| [`python:S5918`](python_S5918.md) | Tests should be skipped explicitly | CODE_SMELL | MINOR |
| [`python:S5953`](python_S5953.md) | Variables, classes and functions should be either defined or imported | BUG | BLOCKER |
| [`python:S5994`](python_S5994.md) | Regex patterns following a possessive quantifier should not always fail | BUG | CRITICAL |
| [`python:S5996`](python_S5996.md) | Regex boundaries should not be used in a way that can never be matched | BUG | CRITICAL |
| [`python:S6001`](python_S6001.md) | Back references in regular expressions should only refer to capturing groups that are matched before the reference | BUG | CRITICAL |
| [`python:S6002`](python_S6002.md) | Regex lookahead assertions should not be contradictory | BUG | CRITICAL |
| [`python:S6019`](python_S6019.md) | Reluctant quantifiers in regular expressions should be followed by an expression that can't match the empty string | CODE_SMELL | MAJOR |
| [`python:S6035`](python_S6035.md) | Single-character alternations in regular expressions should be replaced with character classes | CODE_SMELL | MAJOR |
| [`python:S6243`](python_S6243.md) | Reusable resources should be initialized at construction time of Lambda functions | CODE_SMELL | MAJOR |
| [`python:S6245`](python_S6245.md) | Disabling server-side encryption of S3 buckets is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`python:S6246`](python_S6246.md) | Lambdas should not invoke other lambdas synchronously | CODE_SMELL | MINOR |
| [`python:S6249`](python_S6249.md) | Authorizing HTTP communications with S3 buckets is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S6252`](python_S6252.md) | Disabling versioning of S3 buckets is security-sensitive | SECURITY_HOTSPOT | MINOR |
| [`python:S6262`](python_S6262.md) | AWS region should not be set with a hardcoded String | CODE_SMELL | MINOR |
| [`python:S6265`](python_S6265.md) | Granting access to S3 buckets to all or authenticated users is security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`python:S6270`](python_S6270.md) | Policies authorizing public access to resources are security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`python:S6275`](python_S6275.md) | Using unencrypted EBS volumes is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`python:S6281`](python_S6281.md) | Allowing public ACLs or policies on a S3 bucket is security-sensitive | SECURITY_HOTSPOT | CRITICAL |
| [`python:S6302`](python_S6302.md) | Policies granting all privileges are security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`python:S6303`](python_S6303.md) | Using unencrypted RDS DB resources is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`python:S6304`](python_S6304.md) | Policies granting access to all resources of an account are security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`python:S6308`](python_S6308.md) | Using unencrypted OpenSearch domains is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`python:S6317`](python_S6317.md) | AWS IAM policies should limit the scope of permissions given | VULNERABILITY | CRITICAL |
| [`python:S6319`](python_S6319.md) | Using unencrypted SageMaker notebook instances is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`python:S6321`](python_S6321.md) | Administration services access should be restricted to specific IP addresses | VULNERABILITY | MINOR |
| [`python:S6323`](python_S6323.md) | Alternation in regular expressions should not contain empty alternatives | BUG | MAJOR |
| [`python:S6326`](python_S6326.md) | Regular expressions should not contain multiple spaces | CODE_SMELL | MAJOR |
| [`python:S6327`](python_S6327.md) | Using unencrypted SNS topics is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`python:S6328`](python_S6328.md) | Replacement strings should reference existing regular expression groups | BUG | MAJOR |
| [`python:S6329`](python_S6329.md) | Allowing public network access to cloud resources is security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`python:S6330`](python_S6330.md) | Using unencrypted SQS queues is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`python:S6331`](python_S6331.md) | Regular expressions should not contain empty groups | CODE_SMELL | MAJOR |
| [`python:S6332`](python_S6332.md) | Using unencrypted EFS file systems is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`python:S6333`](python_S6333.md) | Creating public APIs is security-sensitive | SECURITY_HOTSPOT | BLOCKER |
| [`python:S6353`](python_S6353.md) | Regular expression quantifiers and character classes should be used concisely | CODE_SMELL | MINOR |
| [`python:S6377`](python_S6377.md) | XML signatures should be validated securely | VULNERABILITY | MAJOR |
| [`python:S6395`](python_S6395.md) | Non-capturing groups without quantifier should not be used | CODE_SMELL | MAJOR |
| [`python:S6396`](python_S6396.md) | Superfluous curly brace quantifiers should be avoided | CODE_SMELL | MAJOR |
| [`python:S6397`](python_S6397.md) | Character classes in regular expressions should not contain only one character | CODE_SMELL | MAJOR |
| [`python:S6418`](python_S6418.md) | Secrets should not be hard-coded | VULNERABILITY | BLOCKER |
| [`python:S6437`](python_S6437.md) | Credentials should not be hard-coded | VULNERABILITY | BLOCKER |
| [`python:S6463`](python_S6463.md) | Allowing unrestricted outbound communications is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`python:S6468`](python_S6468.md) | ExceptionGroup and BaseExceptionGroup should not be caught with except* | BUG | MAJOR |
| [`python:S6537`](python_S6537.md) | Octal escape sequences should not be used in regular expressions | CODE_SMELL | MAJOR |
| [`python:S6538`](python_S6538.md) | Function returns should have type hints | CODE_SMELL | MAJOR |
| [`python:S6540`](python_S6540.md) | Function parameters should have type hints | CODE_SMELL | MAJOR |
| [`python:S6542`](python_S6542.md) | Any should not be used as a type hint | CODE_SMELL | MAJOR |
| [`python:S6543`](python_S6543.md) | Type hints of generic types should specify their type parameters | CODE_SMELL | MAJOR |
| [`python:S6545`](python_S6545.md) | Built-in generic types should be preferred over the typing module in type hints | CODE_SMELL | MINOR |
| [`python:S6546`](python_S6546.md) | Union type expressions should be preferred over "typing.Union" in type hints | CODE_SMELL | MAJOR |
| [`python:S6552`](python_S6552.md) | The '@receiver' (Django) and '@route' (Flask) decorators should be the outermost decorators | BUG | MAJOR |
| [`python:S6553`](python_S6553.md) | 'null=True' should not be used on string-based fields in Django models | CODE_SMELL | MAJOR |
| [`python:S6554`](python_S6554.md) | Django models should define a "__str__" method | CODE_SMELL | MAJOR |
| [`python:S6556`](python_S6556.md) | "locals()" should not be passed to a Django "render()" function | CODE_SMELL | MAJOR |
| [`python:S6559`](python_S6559.md) | Fields of a Django ModelForm should be defined explicitly | CODE_SMELL | MAJOR |
| [`python:S6560`](python_S6560.md) | The "safe" flag should be set to "False" when serializing non-dictionary objects in Django JSON-encoded responses. | BUG | MAJOR |
| [`python:S6659`](python_S6659.md) | 'startswith' or 'endswith' methods should be used instead of string slicing in condition expressions | CODE_SMELL | MINOR |
| [`python:S6660`](python_S6660.md) | "isinstance()" should be preferred to direct type comparisons | CODE_SMELL | MINOR |
| [`python:S6661`](python_S6661.md) | Assignments of lambdas to variables should be replaced by function definitions | CODE_SMELL | MINOR |
| [`python:S6662`](python_S6662.md) | Set members and dictionary keys should be hashable | BUG | MAJOR |
| [`python:S6663`](python_S6663.md) | Sequence indexes must have an __index__ method | BUG | MAJOR |
| [`python:S6709`](python_S6709.md) | Results that depend on random number generation should be reproducible | CODE_SMELL | MAJOR |
| [`python:S6711`](python_S6711.md) | numpy.random.Generator should be preferred to numpy.random.RandomState | CODE_SMELL | MAJOR |
| [`python:S6714`](python_S6714.md) | Passing a list to np.array should be preferred over passing a generator | CODE_SMELL | MAJOR |
| [`python:S6725`](python_S6725.md) | Equality checks should not be made against "numpy.nan" | BUG | BLOCKER |
| [`python:S6727`](python_S6727.md) | The abs_tol parameter should be provided when using math.isclose to compare values to 0 | BUG | CRITICAL |
| [`python:S6729`](python_S6729.md) | np.nonzero should be preferred over np.where when only the condition parameter is set | CODE_SMELL | CRITICAL |
| [`python:S6730`](python_S6730.md) | Deprecated NumPy aliases of built-in types should not be used | CODE_SMELL | MAJOR |
| [`python:S6734`](python_S6734.md) | inplace=True should not be used when modifying a Pandas DataFrame | CODE_SMELL | CRITICAL |
| [`python:S6735`](python_S6735.md) | When using pandas.merge or pandas.join, the parameters on, how and validate should be provided | CODE_SMELL | MAJOR |
| [`python:S6740`](python_S6740.md) | 'dtype' parameter should be provided when using 'pandas.read_csv' or 'pandas.read_table' | CODE_SMELL | MAJOR |
| [`python:S6741`](python_S6741.md) | The "pandas.DataFrame.to_numpy()" method should be preferred to the "pandas.DataFrame.values" attribute | CODE_SMELL | MAJOR |
| [`python:S6742`](python_S6742.md) | pandas.pipe method should be preferred over long chains of instructions | CODE_SMELL | MAJOR |
| [`python:S6779`](python_S6779.md) | Flask secret keys should not be disclosed | VULNERABILITY | BLOCKER |
| [`python:S6781`](python_S6781.md) | JWT secret keys should not be disclosed | VULNERABILITY | BLOCKER |
| [`python:S6785`](python_S6785.md) | GraphQL queries should not be vulnerable to Denial of Service attacks | VULNERABILITY | CRITICAL |
| [`python:S6786`](python_S6786.md) | GraphQL introspection should be disabled in production | VULNERABILITY | MAJOR |
| [`python:S6792`](python_S6792.md) | Generic classes should be defined using the type parameter syntax | CODE_SMELL | MAJOR |
| [`python:S6794`](python_S6794.md) | Type aliases should be declared with a "type" statement | CODE_SMELL | MAJOR |
| [`python:S6795`](python_S6795.md) | Generic type statements should not use "TypeVars" | CODE_SMELL | MAJOR |
| [`python:S6796`](python_S6796.md) | Generic functions should be defined using the type parameter syntax | CODE_SMELL | MAJOR |
| [`python:S6799`](python_S6799.md) | "f-strings" should not be nested too deeply | CODE_SMELL | MAJOR |
| [`python:S6863`](python_S6863.md) | Flask error handlers should set HTTP status code | BUG | MAJOR |
| [`python:S6882`](python_S6882.md) | Constructor attributes of date and time objects should be in the range of possible values | CODE_SMELL | CRITICAL |
| [`python:S6883`](python_S6883.md) | The 12-hour format should be used with the AM/PM marker, otherwise the 24-hour format should be used | CODE_SMELL | CRITICAL |
| [`python:S6887`](python_S6887.md) | "pytz.timezone" should not be passed to the "datetime.datetime" constructor | CODE_SMELL | CRITICAL |
| [`python:S6890`](python_S6890.md) | "zoneinfo" should be preferred to "pytz" when using Python 3.9 and later | CODE_SMELL | CRITICAL |
| [`python:S6894`](python_S6894.md) | Dates should be formatted correctly when using "pandas.to_datetime" with "dayfirst" or "yearfirst" arguments | CODE_SMELL | CRITICAL |
| [`python:S6900`](python_S6900.md) | Numpy weekmask should have a valid value | CODE_SMELL | CRITICAL |
| [`python:S6903`](python_S6903.md) | Using timezone-aware "datetime" objects should be preferred over using "datetime.datetime.utcnow" and "datetime.datetime.utcfromtimestamp" | CODE_SMELL | CRITICAL |
| [`python:S6908`](python_S6908.md) | "tensorflow.function" should not be recursive | CODE_SMELL | MAJOR |
| [`python:S6911`](python_S6911.md) | "tf.function" should not depend on global or free Python variables | CODE_SMELL | MAJOR |
| [`python:S6918`](python_S6918.md) | "tf.Variable" objects should be singletons when created inside of a "tf.function" | CODE_SMELL | MAJOR |
| [`python:S6919`](python_S6919.md) | The "input_shape" parameter should not be specified for "tf.keras.Model" subclasses | CODE_SMELL | MAJOR |
| [`python:S6925`](python_S6925.md) | The "validate_indices" argument should not be set for "tf.gather" function call | CODE_SMELL | MAJOR |
| [`python:S6928`](python_S6928.md) | Python side effects should not be used inside a "tf.function" | CODE_SMELL | CRITICAL |
| [`python:S6929`](python_S6929.md) | The reduction axis/dimension should be specified when using reduction operations | CODE_SMELL | MAJOR |
| [`python:S6965`](python_S6965.md) | REST API actions should be annotated with an HTTP verb attribute | CODE_SMELL | MAJOR |
| [`python:S6969`](python_S6969.md) | "memory" parameter should be specified for Scikit-Learn Pipeline | CODE_SMELL | MINOR |
| [`python:S6971`](python_S6971.md) | Transformers should not be accessed directly when a Scikit-Learn Pipeline uses caching | BUG | CRITICAL |
| [`python:S6972`](python_S6972.md) | Nested estimator parameters modification in a Pipeline should refer to valid parameters | CODE_SMELL | MAJOR |
| [`python:S6973`](python_S6973.md) | Important hyperparameters should be specified for machine learning libraries' estimators and optimizers | CODE_SMELL | MAJOR |
| [`python:S6974`](python_S6974.md) | Subclasses of Scikit-Learn's "BaseEstimator" should not set attributes ending with "_" in the "__init__" method | CODE_SMELL | CRITICAL |
| [`python:S6978`](python_S6978.md) | Subclasses of "torch.nn.Module" should call the initializer | BUG | MAJOR |
| [`python:S6979`](python_S6979.md) | "torch.tensor" should be used instead of "torch.autograd.Variable" | CODE_SMELL | MAJOR |
| [`python:S6982`](python_S6982.md) | "model.eval()" or "model.train()" should be called after loading the state of a PyTorch model | CODE_SMELL | MAJOR |
| [`python:S6983`](python_S6983.md) | The "num_workers" parameter should be specified for "torch.utils.data.DataLoader" | CODE_SMELL | MINOR |
| [`python:S6984`](python_S6984.md) | Einops pattern should be valid | BUG | CRITICAL |
| [`python:S6985`](python_S6985.md) | Usage of "torch.load" can lead to untrusted code execution | SECURITY_HOTSPOT | CRITICAL |
| [`python:S7483`](python_S7483.md) | Asynchronous functions should not accept timeout parameters | CODE_SMELL | MAJOR |
| [`python:S7484`](python_S7484.md) | Events should be used instead of `sleep` in asynchronous loops | CODE_SMELL | MAJOR |
| [`python:S7486`](python_S7486.md) | Long sleep durations should use sleep_forever() instead of arbitrary intervals | CODE_SMELL | MINOR |
| [`python:S7487`](python_S7487.md) | Async functions should not contain synchronous subprocess calls | BUG | MAJOR |
| [`python:S7488`](python_S7488.md) | Use non-blocking sleep functions in asynchronous code | BUG | MAJOR |
| [`python:S7489`](python_S7489.md) | Async functions should not contain synchronous OS calls | BUG | MAJOR |
| [`python:S7490`](python_S7490.md) | Cancellation scopes should contain checkpoints | BUG | MAJOR |
| [`python:S7491`](python_S7491.md) | Checkpoints should be used instead of sleep(0) | CODE_SMELL | MINOR |
| [`python:S7492`](python_S7492.md) | List comprehensions should not be used with "any()" or "all()" | CODE_SMELL | MINOR |
| [`python:S7493`](python_S7493.md) | Async functions should not contain synchronous file operations | BUG | MAJOR |
| [`python:S7494`](python_S7494.md) | Comprehensions should be used instead of constructors around generator expressions | CODE_SMELL | MINOR |
| [`python:S7496`](python_S7496.md) | Creation of collections with literals or comprehensions should not be wrapped in type constructors | CODE_SMELL | MINOR |
| [`python:S7497`](python_S7497.md) | Cancellation exceptions should be re-raised after cleanup | BUG | MAJOR |
| [`python:S7498`](python_S7498.md) | Literal syntax should be preferred when creating empty collections or dictionaries with keyword arguments | CODE_SMELL | MINOR |
| [`python:S7499`](python_S7499.md) | Async functions should not contain synchronous HTTP client calls | BUG | MAJOR |
| [`python:S7500`](python_S7500.md) | Comprehensions only used to copy should be replaced with the respective constructor calls | CODE_SMELL | MINOR |
| [`python:S7501`](python_S7501.md) | Async functions should not contain input() calls | BUG | MAJOR |
| [`python:S7502`](python_S7502.md) | Asyncio tasks should be saved to prevent premature garbage collection | BUG | MAJOR |
| [`python:S7503`](python_S7503.md) | Async functions should use async features | CODE_SMELL | MINOR |
| [`python:S7504`](python_S7504.md) | When iterating over an iterable object, using "list()" should be avoided | CODE_SMELL | MINOR |
| [`python:S7505`](python_S7505.md) | Generators and comprehensions should be preferred over the usage of "map" and "lambda" when creating collection | CODE_SMELL | MAJOR |
| [`python:S7506`](python_S7506.md) | Dictionary comprehension should not use a static key | CODE_SMELL | CRITICAL |
| [`python:S7507`](python_S7507.md) | "defaultdict" should not be initialized with "default_factory" as a keyword argument | CODE_SMELL | MAJOR |
| [`python:S7508`](python_S7508.md) | Redundant collection functions should be avoided | CODE_SMELL | MINOR |
| [`python:S7510`](python_S7510.md) | The "sorted" function call should not be passed to the "reversed" function as an argument | CODE_SMELL | MAJOR |
| [`python:S7511`](python_S7511.md) | Passing a reversed iterable to "set()", "sorted()", or "reversed()" should be avoided | CODE_SMELL | MAJOR |
| [`python:S7512`](python_S7512.md) | Using ".items()" to iterate over a dictionary should be avoided if possible. | CODE_SMELL | MAJOR |
| [`python:S7513`](python_S7513.md) | TaskGroup/Nursery should not be used for a single start call | CODE_SMELL | MINOR |
| [`python:S7514`](python_S7514.md) | Control flow statements should not be used inside TaskGroup or Nursery blocks | BUG | MAJOR |
| [`python:S7515`](python_S7515.md) | "async with" should be used for asynchronous resource management | BUG | MAJOR |
| [`python:S7516`](python_S7516.md) | "sorted" should not be wrapped directly inside "set" | CODE_SMELL | MINOR |
| [`python:S7517`](python_S7517.md) | Iteration over a dictionary key value pairs should be done with the items() method call | CODE_SMELL | MAJOR |
| [`python:S7519`](python_S7519.md) | Populating a dictionary with a constant value should be done with dict.fromkeys() method call | CODE_SMELL | MINOR |
| [`python:S7608`](python_S7608.md) | S3 operations should verify bucket ownership using ExpectedBucketOwner parameter | VULNERABILITY | MAJOR |
| [`python:S7609`](python_S7609.md) | AWS CloudWatch metrics namespace should not begin with `AWS/` | CODE_SMELL | MAJOR |
| [`python:S7613`](python_S7613.md) | AWS Lambda handlers should return only JSON serializable values | BUG | MAJOR |
| [`python:S7614`](python_S7614.md) | AWS Lambda handlers must not be an async function | CODE_SMELL | MINOR |
| [`python:S7617`](python_S7617.md) | Reserved environment variable names should not be overridden in Lambda functions | CODE_SMELL | MAJOR |
| [`python:S7618`](python_S7618.md) | Network calls in AWS Lambda functions shouldn't be made without explicit timeout parameters | BUG | MAJOR |
| [`python:S7619`](python_S7619.md) | "botocore.exceptions.ClientError" should be explicitly caught and handled | CODE_SMELL | MAJOR |
| [`python:S7620`](python_S7620.md) | AWS Lambda handlers should clean up temporary files in /tmp directory | BUG | MAJOR |
| [`python:S7621`](python_S7621.md) | AWS waiters should be used instead of custom polling loops | CODE_SMELL | MAJOR |
| [`python:S7622`](python_S7622.md) | boto3 operations that support pagination should be performed using paginators or manual pagination handling | CODE_SMELL | MAJOR |
| [`python:S7625`](python_S7625.md) | Long-term AWS access keys should not be used directly in code | VULNERABILITY | BLOCKER |
| [`python:S7632`](python_S7632.md) | Issue suppression comment should have the correct format | CODE_SMELL | MAJOR |
| [`python:S7931`](python_S7931.md) | "NotImplemented" should not be used in boolean contexts | BUG | BLOCKER |
| [`python:S7941`](python_S7941.md) | Compression modules should be imported from the compression namespace | CODE_SMELL | MINOR |
| [`python:S7942`](python_S7942.md) | Template strings should be processed before use | BUG | BLOCKER |
| [`python:S7943`](python_S7943.md) | Template and str should not be concatenated directly | BUG | BLOCKER |
| [`python:S7945`](python_S7945.md) | Template string processing should use structural pattern matching | CODE_SMELL | MAJOR |
| [`python:S8370`](python_S8370.md) | Query parameters should not be used in Flask POST requests | CODE_SMELL | CRITICAL |
| [`python:S8371`](python_S8371.md) | HTTP headers should be accessed safely to avoid KeyError exceptions | BUG | BLOCKER |
| [`python:S8374`](python_S8374.md) | Flask class-based view decorators should be applied using the "decorators" attribute | BUG | BLOCKER |
| [`python:S8375`](python_S8375.md) | Flask "preprocess_request()" return values should be handled | BUG | BLOCKER |
| [`python:S8385`](python_S8385.md) | "send_file" should specify "mimetype" or "download_name" when used with file-like objects | BUG | BLOCKER |
| [`python:S8389`](python_S8389.md) | FastAPI file upload endpoints should use "Form()" with Pydantic validators instead of "Body()" or "Depends()" | VULNERABILITY | BLOCKER |
| [`python:S8392`](python_S8392.md) | Web servers should not bind to all network interfaces | VULNERABILITY | BLOCKER |
| [`python:S8396`](python_S8396.md) | Optional Pydantic fields should have explicit default values | CODE_SMELL | CRITICAL |
| [`python:S8397`](python_S8397.md) | FastAPI applications should be passed as import strings when using reload, debug, or workers | CODE_SMELL | BLOCKER |
| [`python:S8400`](python_S8400.md) | Endpoints returning 204 status should have an empty response body | BUG | BLOCKER |
| [`python:S8401`](python_S8401.md) | Child routers should be included before parent router registration | BUG | BLOCKER |
| [`python:S8405`](python_S8405.md) | TestClient requests should use "content" parameter for bytes or text | CODE_SMELL | BLOCKER |
| [`python:S8409`](python_S8409.md) | FastAPI routes should not specify redundant "response_model" parameters | CODE_SMELL | BLOCKER |
| [`python:S8410`](python_S8410.md) | FastAPI dependencies should use "Annotated" type hints | CODE_SMELL | BLOCKER |
| [`python:S8411`](python_S8411.md) | FastAPI path parameters should be included in route function signatures | BUG | BLOCKER |
| [`python:S8412`](python_S8412.md) | Generic route decorators should not be used | CODE_SMELL | MINOR |
| [`python:S8413`](python_S8413.md) | Router prefixes should be defined during "APIRouter" initialization | CODE_SMELL | BLOCKER |
| [`python:S8414`](python_S8414.md) | CORSMiddleware should be added last in the middleware chain | CODE_SMELL | BLOCKER |
| [`python:S8415`](python_S8415.md) | HTTPException responses should be documented in endpoint metadata | CODE_SMELL | MAJOR |
| [`python:S905`](python_S905.md) | Non-empty statements should change control flow or have at least one side-effect | BUG | MAJOR |
| [`python:S930`](python_S930.md) | The number and name of arguments passed to a function should match its parameters | BUG | BLOCKER |
| [`python:S935`](python_S935.md) | Functions and methods should only return expected values | BUG | BLOCKER |
| [`pythonarchitecture:S7788`](pythonarchitecture_S7788.md) | Relationships should align with the intended architecture | CODE_SMELL | MAJOR |
| [`pythonarchitecture:S7789`](pythonarchitecture_S7789.md) | Files should be located according to the intended architecture | CODE_SMELL | MAJOR |
| [`pythonarchitecture:S8134`](pythonarchitecture_S8134.md) | Forbidden relationships should be removed to solve tangles as directed by the project's architect | CODE_SMELL | MAJOR |
| [`pythonarchitecture:S8464`](pythonarchitecture_S8464.md) | Intended architecture components should be implemented | CODE_SMELL | MAJOR |
| [`pythonarchitecture:S8483`](pythonarchitecture_S8483.md) | Architecture directive to rename a component should be applied | CODE_SMELL | MAJOR |
| [`pythonarchitecture:S8484`](pythonarchitecture_S8484.md) | Architecture directive to move a component should be applied | CODE_SMELL | MAJOR |
| [`pythonarchitecture:S8487`](pythonarchitecture_S8487.md) | Relationships should align with the interface design of the intended architecture | CODE_SMELL | MAJOR |
| [`pythonbugs:S2259`](pythonbugs_S2259.md) | Attributes should not be accessed on "None" values | BUG | MAJOR |
| [`pythonbugs:S2583`](pythonbugs_S2583.md) | Conditionally executed code should be reachable | BUG | MAJOR |
| [`pythonbugs:S2589`](pythonbugs_S2589.md) | Boolean expressions should not be gratuitous | CODE_SMELL | MAJOR |
| [`pythonbugs:S3518`](pythonbugs_S3518.md) | Zero should not be a possible denominator | BUG | CRITICAL |
| [`pythonbugs:S5633`](pythonbugs_S5633.md) | Dictionary unpacking should only be done with "mapping" objects | BUG | BLOCKER |
| [`pythonbugs:S6417`](pythonbugs_S6417.md) | Collections should not be modified while they are iterated | BUG | MAJOR |
| [`pythonbugs:S6464`](pythonbugs_S6464.md) | Non-existent dictionary keys should not be accessed | BUG | CRITICAL |
| [`pythonbugs:S6465`](pythonbugs_S6465.md) | Unpacking should be done with the same number of elements of the iterable. | BUG | CRITICAL |
| [`pythonbugs:S6466`](pythonbugs_S6466.md) | Accessing sequence elements should not trigger an IndexError | BUG | CRITICAL |
| [`pythonbugs:S6886`](pythonbugs_S6886.md) | offset-naive datetime.time and datetime.datetime objects should not be compared with offset-aware ones | BUG | CRITICAL |
| [`pythonbugs:S6899`](pythonbugs_S6899.md) | datetime.datetime objects should not be compared with datetime.date objects | BUG | CRITICAL |
| [`pythonenterprise:S7181`](pythonenterprise_S7181.md) | PySpark Window functions should always specify a frame | CODE_SMELL | CRITICAL |
| [`pythonenterprise:S7182`](pythonenterprise_S7182.md) | The "subset" argument should be provided when using PySpark DataFrame "dropDuplicates" method | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7187`](pythonenterprise_S7187.md) | PySpark Pandas DataFrame columns should not use a reserved name | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7189`](pythonenterprise_S7189.md) | PySpark DataFrames used multiple times should be cached or persisted | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7191`](pythonenterprise_S7191.md) | "withColumns" method should be preferred over "withColumn" when multiple columns are specified | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7192`](pythonenterprise_S7192.md) | The "how" parameter should be specified when joining two PySpark DataFrames | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7193`](pythonenterprise_S7193.md) | PySpark DataFrame toPandas function should be avoided | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7195`](pythonenterprise_S7195.md) | PySpark lit(None) should be used when populating empty columns | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7196`](pythonenterprise_S7196.md) | Complex logic provided to PySpark "withColumn", "filter" and "when"  methods should be refactored into separate expressions | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7468`](pythonenterprise_S7468.md) | PySpark "dropDuplicates" subset argument should not be provided with an empty list | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7469`](pythonenterprise_S7469.md) | PySpark's "DataFrame" column names should be unique | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7470`](pythonenterprise_S7470.md) | PySpark's "RDD.groupByKey", when used in conjunction with "RDD.mapValues" with a commutative and associative operation, should be replaced by "RDD.reduceByKey" | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7471`](pythonenterprise_S7471.md) | "master" and "appName" should be set when constructing PySpark "SparkContext"s and "SparkSession"s | CODE_SMELL | MINOR |
| [`pythonenterprise:S7616`](pythonenterprise_S7616.md) | Numerically stable PyTorch functions should be used instead of their unstable equivalents | CODE_SMELL | BLOCKER |
| [`pythonenterprise:S7675`](pythonenterprise_S7675.md) | Tensor copying should use recommended methods | CODE_SMELL | BLOCKER |
| [`pythonenterprise:S7693`](pythonenterprise_S7693.md) | Operating AI agents without predefined boundaries is security-sensitive. | SECURITY_HOTSPOT | MAJOR |
| [`pythonenterprise:S7695`](pythonenterprise_S7695.md) | "super()" calls should not be used in TorchScript methods | BUG | BLOCKER |
| [`pythonenterprise:S7698`](pythonenterprise_S7698.md) | AI agent code execution without sandboxing is security-sensitive | SECURITY_HOTSPOT | MAJOR |
| [`pythonenterprise:S7702`](pythonenterprise_S7702.md) | Specify "start_dim" when using "torch.flatten" to preserve batch dimension | CODE_SMELL | CRITICAL |
| [`pythonenterprise:S7703`](pythonenterprise_S7703.md) | Method calls should use parentheses when saving PyTorch model state | BUG | BLOCKER |
| [`pythonenterprise:S7704`](pythonenterprise_S7704.md) | PyTorch module classes should not be instantiated inline in forward methods | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7706`](pythonenterprise_S7706.md) | Use PyTorch Lightning's built-in checkpointing instead of manual checkpoint saving | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7708`](pythonenterprise_S7708.md) | Tensors should not be concatenated incrementally in loops | CODE_SMELL | MAJOR |
| [`pythonenterprise:S7710`](pythonenterprise_S7710.md) | Use "torch.empty()" instead of list comprehensions for empty tensor initialization | CODE_SMELL | MINOR |
| [`pythonenterprise:S7713`](pythonenterprise_S7713.md) | Tensor operations should rely on automatic broadcasting instead of manual expansion | CODE_SMELL | BLOCKER |
| [`pythonenterprise:S8434`](pythonenterprise_S8434.md) | Time-dependent expressions should not be used in class attributes | BUG | CRITICAL |
| [`pythonenterprise:S8435`](pythonenterprise_S8435.md) | Sensitive data should not be passed in URL query parameters | VULNERABILITY | BLOCKER |
| [`pythonenterprise:S8437`](pythonenterprise_S8437.md) | Class-Based Views should override "get_context_data" correctly | BUG | CRITICAL |
| [`pythonenterprise:S8438`](pythonenterprise_S8438.md) | Django view functions should declare URL parameters explicitly | CODE_SMELL | CRITICAL |
| [`pythonenterprise:S8439`](pythonenterprise_S8439.md) | Django view functions should include all URL parameters in their signature | BUG | BLOCKER |
| [`pythonenterprise:S8440`](pythonenterprise_S8440.md) | Querysets should use "select_related()" or "prefetch_related()" to avoid N+1 queries | CODE_SMELL | CRITICAL |
| [`pythonenterprise:S8443`](pythonenterprise_S8443.md) | Django Command classes should inherit from BaseCommand | BUG | BLOCKER |
| [`pythonenterprise:S8486`](pythonenterprise_S8486.md) | Django middleware should call super().__init__() with appropriate parameters | BUG | BLOCKER |
| [`pythonsecurity:S2076`](pythonsecurity_S2076.md) | OS commands should not be vulnerable to command injection attacks | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S2078`](pythonsecurity_S2078.md) | LDAP queries should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S2083`](pythonsecurity_S2083.md) | I/O function calls should not be vulnerable to path injection attacks | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S2091`](pythonsecurity_S2091.md) | XPath expressions should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S2631`](pythonsecurity_S2631.md) | Regular expressions should not be vulnerable to Denial of Service attacks | VULNERABILITY | CRITICAL |
| [`pythonsecurity:S3649`](pythonsecurity_S3649.md) | Database queries should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S5131`](pythonsecurity_S5131.md) | Endpoints should not be vulnerable to reflected cross-site scripting (XSS) attacks | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S5135`](pythonsecurity_S5135.md) | Deserialization should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S5144`](pythonsecurity_S5144.md) | Server-side requests should not be vulnerable to forging attacks | VULNERABILITY | MAJOR |
| [`pythonsecurity:S5145`](pythonsecurity_S5145.md) | Logging should not be vulnerable to injection attacks | VULNERABILITY | MINOR |
| [`pythonsecurity:S5146`](pythonsecurity_S5146.md) | HTTP request redirections should not be open to forging attacks | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S5147`](pythonsecurity_S5147.md) | NoSQL operations should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S5334`](pythonsecurity_S5334.md) | Dynamic code execution should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S5496`](pythonsecurity_S5496.md) | Server-side templates should not be vulnerable to injection attacks | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S6096`](pythonsecurity_S6096.md) | Extracting archives should not lead to zip slip vulnerabilities | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S6287`](pythonsecurity_S6287.md) | Applications should not create session cookies from untrusted input | VULNERABILITY | MAJOR |
| [`pythonsecurity:S6350`](pythonsecurity_S6350.md) | System command arguments constructed from user input should be validated | VULNERABILITY | MAJOR |
| [`pythonsecurity:S6547`](pythonsecurity_S6547.md) | Environment variables should not be defined from untrusted input | VULNERABILITY | MAJOR |
| [`pythonsecurity:S6549`](pythonsecurity_S6549.md) | Accessing files should not lead to filesystem oracle attacks | VULNERABILITY | MAJOR |
| [`pythonsecurity:S6639`](pythonsecurity_S6639.md) | Memory allocations should not be vulnerable to Denial of Service attacks | VULNERABILITY | MAJOR |
| [`pythonsecurity:S6680`](pythonsecurity_S6680.md) | Loop boundaries should not be vulnerable to injection attacks | VULNERABILITY | CRITICAL |
| [`pythonsecurity:S6776`](pythonsecurity_S6776.md) | Stack traces should not be disclosed | VULNERABILITY | MINOR |
| [`pythonsecurity:S6839`](pythonsecurity_S6839.md) | HTTP response headers should not be vulnerable to response splitting attacks | VULNERABILITY | BLOCKER |
| [`pythonsecurity:S7044`](pythonsecurity_S7044.md) | Server-side requests should not be vulnerable to traversing attacks | VULNERABILITY | MAJOR |
| [`pythonsecurity:S7518`](pythonsecurity_S7518.md) | Privileged prompts should not be vulnerable to injection attacks | VULNERABILITY | MINOR |
