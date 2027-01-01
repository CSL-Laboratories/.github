# Contributing

This guide covers CSL Laboratories repositories that do not have their own
`CONTRIBUTING.md`. If a repository has one, follow that file instead.

Everyone taking part is expected to follow the
[code of conduct](CODE_OF_CONDUCT.md).

## Reporting Issues

**Security problems do not belong in public issues.** Follow the
[security policy](SECURITY.md).

For anything else, search the existing issues first. A good bug report has:

- The commit or version you used, your operating system, and your runtime version
- The smallest set of steps that shows the problem
- What you expected, and what happened instead, with the exact error text

For a feature, describe the problem before the solution. Please open an issue
before you start a large change, so we can agree on the approach first.

## Pull Requests

- **Make one change per pull request.** Send refactoring separately from
  changes in behavior.
- **Keep it small.** A reviewer should be able to read the whole diff in one
  sitting.
- **Explain why.** The diff shows what changed. The description should give the
  reason, the alternatives that matter, and any known limits.
- **Update the documentation** in the same pull request when behavior changes.
- **Review it yourself first.** You are responsible for every line you submit,
  whichever tools you used to write it.

## Tests

Every change in behavior needs a test that proves it (RED -> GREEN):

1. **RED:** write the test and run it without your change. It must fail, and for
   the reason you expect.
2. **GREEN:** make the change and run the same test. It must pass.
3. Run the repository's full test suite.

Put the commands you ran and both results in the pull request description. If a
change cannot be tested automatically, say why and describe how you checked it.

Do not skip, delete, or loosen an existing test to make a change pass. If the
test is wrong, explain that in the pull request.

## File Hygiene

- Use 7-bit ASCII and LF line endings in text files.
- Leave no trailing whitespace. `git diff --check` finds it.
- Never commit credentials, personal data, or paths from your own machine.
- Leave out generated files and unrelated formatting changes.

## Licensing

Contributions to a repository licensed under Apache-2.0 are accepted under that
same license (inbound = outbound), as described in section 5 of the
[Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). You keep the
copyright to your work.

Submit only work that you have the right to license this way. If a repository
has no `LICENSE` file, open an issue to ask about licensing before you send code.
