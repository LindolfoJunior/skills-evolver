# Engineering review contract

Provide the reviewer with:

- original objective and acceptance criteria;
- repository rules and relevant architecture;
- diff or changed artifacts;
- implementation decisions and assumptions;
- executed verification commands and results;
- known limitations and residual risks.

Return:

- findings ordered by severity and supported by file or artifact evidence;
- missing or insufficient tests;
- security, compatibility, data, and operational risks;
- an outcome of `approved`, `approved-with-notes`, or `changes-required`.

Review is read-only unless the user explicitly requests fixes.
