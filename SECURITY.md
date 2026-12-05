# Security policy

Report a vulnerability privately, through GitHub: open the repository's
**Security** tab and choose **Report a vulnerability**. Only the maintainers
see the report, and the fix and the advisory are coordinated there. Do not
file a public issue for an exploitable bug.

Please include the affected repository and version, minimal steps to
reproduce, and what you think the impact is. Do not attach malware or live
exploit binaries; a SHA-256 hash and a description of the sample are enough
to start.

Fixes land on the default branch first and ship with the next release. Allow
a reasonable window for a fix before disclosing publicly.

A repository with its own `SECURITY.md` (for example
[Fission](https://github.com/fission-systems/Fission/blob/main/SECURITY.md))
may add details, such as which crashes count as security bugs; its policy
takes precedence.
