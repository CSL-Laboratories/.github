# Security Policy

This policy covers CSL Laboratories repositories that do not have their own
`SECURITY.md`. If a repository has one, follow that file instead.

## Reporting a Vulnerability

Do not report a suspected vulnerability in a public issue, pull request, or
discussion. Use one of these private channels:

1. **GitHub Private Vulnerability Reporting (preferred).** In the affected
   repository, open the **Security** tab and choose **Report a vulnerability**.
2. **Email.** If that button is not shown, or you do not use GitHub, write to
   security@csl-laboratories.com.

If you are not sure which repository is affected, use email.

## What to Include

Send what you have. A partial report is better than a late one.

- The repository, and the commit or released version you tested
- The operating system, runtime version, and any configuration that matters
- Steps to reproduce, ideally a small script or a failing test
- What an attacker gains, and what access they need first
- Whether the issue is already public or known to anyone else

Use made-up credentials and data. Do not send real secrets or other people's
personal information.

## Response Targets

These are targets, not a contractual service level. Times run from when we
receive your report.

| Step | Target |
|---|---|
| Acknowledge the report | Within 3 business days |
| Triage it and tell you our decision | Within 14 calendar days |
| Agree on public disclosure | Within 90 calendar days, unless we agree on another date |

If we miss a target, please ask for an update on the same private thread.

If we accept the report, we will work on a fix, tell you when it is released,
and credit you if you want. If we decline it, we will explain why.

## Scope

In scope:

- Code and released packages in public CSL Laboratories repositories
- Build, release, and automation configuration in those repositories
- The website at https://csl-laboratories.com

Out of scope:

- Third-party services, and AI models or coding agents made by other vendors.
  Report those to the vendor.
- Vulnerabilities in a dependency that do not affect how our code uses it.
  Report those to its maintainers.
- Denial of service by traffic volume, social engineering, and physical attacks
- Scanner output with no demonstrated security impact

## Safe Harbor

We consider security research done in good faith under this policy to be
authorized. We will not start or support legal action against you for it. If
someone else takes legal action over research that followed this policy, we
will make it known that we authorized the research.

Good faith means that you:

- Test only on systems and accounts you own or have permission to use
- Avoid harming privacy, data, or the availability of a service
- Stop and report as soon as you reach data that is not yours, and do not keep
  or share it
- Give us a reasonable chance to fix the issue before you make it public

We cannot authorize testing of systems that belong to others. If you are not
sure whether something is allowed, ask us first by email.
