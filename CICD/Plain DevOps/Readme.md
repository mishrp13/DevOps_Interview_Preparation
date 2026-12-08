```

Section 1: GitHub Actions – Core concepts (Questions 1–10)
1. What is GitHub Actions, and how does it work?

GitHub Actions is a CI/CD automation platform integrated into GitHub. It automates software workflows such as building, testing, scanning, and deploying applications.

Main components:
- Workflow: YAML file inside .github/workflows/.
- Event: Trigger such as push, pull_request, or workflow_dispatch.
- Job: A group of steps running on a runner.
- Step: Individual command or action.
- Runner: Machine executing the workflow.
- Action: Reusable unit of automation.
2. What is the difference between a job and a step?
- Job: Contains multiple steps and runs on a runner.
- Step: Executes an individual command or action within a job.
Example:
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Install Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Run tests
        run: pytest


3. What are GitHub-hosted and self-hosted runners?
GitHub-hosted	Self-hosted
Managed by GitHub	Managed by organization
No infrastructure maintenance	Requires maintenance
Fresh environment for jobs	Can use persistent infrastructure
Easier setup	More customization

Use self-hosted runners when you need private network access, specialized hardware, or custom build environments.

4. What are the different GitHub Actions triggers?

Common triggers:
- push
- pull_request
- workflow_dispatch
- schedule
- release
- workflow_call
- workflow_run
Example:
on:
  push:
    branches: [main]

  pull_request:
    branches: [main]

  workflow_dispatch:


5. What is the difference between needs and if?
- needs: Defines job dependencies.
- if: Defines conditional execution.
Example:
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - run: echo "Building"

  test:
    needs: build
    runs-on: ubuntu-latest
    steps:
      - run: echo "Testing"


The test job starts only after the build job succeeds.

6. What is the difference between env, vars, and secrets?
- env: Environment variables defined at workflow, job, or step level.
- vars: GitHub configuration variables.
- secrets: Sensitive information such as tokens, passwords, and credentials.
Never store passwords or access tokens in plain-text environment variables or source code.

7. What is the difference between actions/checkout and actions/setup-python?
- checkout: Downloads the repository source code into the runner.
- setup-python: Installs or configures the requested Python version.
8. What is a matrix strategy?

It allows the same job to execute against multiple combinations of configurations.

Example:
strategy:
  matrix:
    python-version: ['3.10', '3.11', '3.12']

steps:
  - uses: actions/setup-python@v5
    with:
      python-version: ${{ matrix.python-version }}


This helps test applications across multiple Python versions.

9. What is the difference between continue-on-error and fail-fast?
- continue-on-error: Allows a step or job to fail without necessarily failing the entire workflow.
- fail-fast: In matrix jobs, cancels remaining jobs after one matrix job fails. It defaults to true.
10. How do you debug a failed GitHub Actions workflow?

My approach:
1. Open the failed workflow run.
2. Identify the failed job and step.
3. Review error logs.
4. Check environment variables and secrets.
5. Verify dependencies and Python versions.
6. Reproduce the issue locally if possible.
7. Fix and rerun the workflow.

Section 2: Reusable Workflows and Composite Actions (Questions 11–17)
11. What are reusable workflows?

Reusable workflows allow us to define a common CI/CD pipeline once and call it from multiple repositories.

Example:

Caller workflow:
jobs:
  ci:
    uses: my-org/central-ci/.github/workflows/python-ci.yml@main
    with:
      python-version: '3.12'


Reusable workflow:
name: Python CI

on:
  workflow_call:
    inputs:
      python-version:
        required: true
        type: string

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: ${{ inputs.python-version }}


12. What are composite actions?

Composite actions combine multiple steps into one reusable action.

They are defined in an action.yml file.

Example:
name: Python Setup
description: Setup Python environment

runs:
  using: composite
  steps:
    - uses: actions/setup-python@v5
      with:
        python-version: '3.12'

    - shell: bash
      run: pip install -r requirements.txt


13. What is the difference between reusable workflows and composite actions?
Reusable workflows	Composite actions
Reuse entire jobs/workflows	Reuse multiple steps
Can contain multiple jobs	Runs as part of a job
Supports job-level configuration	Does not define its own runner
Uses workflow_call	Uses action.yml

14. What are workflow templates?

Workflow templates provide standardized YAML workflows that developers can select when creating repositories.

They help maintain consistent CI/CD practices across an organization.

15. How do you implement organization-wide CI/CD standards?

I would:
1. Create centralized reusable workflows.
2. Develop composite actions for common tasks.
3. Create workflow templates.
4. Enforce branch protection rules.
5. Integrate security scanning.
6. Standardize dependency management.
7. Monitor workflow execution and failures.
16. How do you pass secrets to reusable workflows?

Using explicit secrets:
jobs:
  deploy:
    uses: my-org/ci/.github/workflows/deploy.yml@main
    secrets:
      DEPLOY_TOKEN: ${{ secrets.DEPLOY_TOKEN }}


Alternatively, use secrets: inherit when appropriate and permitted.

17. Can reusable workflows call other reusable workflows?

Yes. Reusable workflows can call other reusable workflows.

However, GitHub limits the nesting depth, and permissions and secrets must be handled carefully.

Section 3: Repository Governance and Security (Questions 18–25)
18. What are branch protection rules?

Branch protection rules prevent unauthorized or unsafe changes to important branches.

Common configurations:
- Require pull request reviews.
- Require status checks.
- Require CODEOWNERS approval.
- Prevent force pushes.
- Restrict branch deletion.
- Require conversation resolution.
19. What is CODEOWNERS?

CODEOWNERS automatically assigns specific reviewers based on the files being changed.

Example:
*                 @my-org/devops-team
.github/          @my-org/platform-team
src/security/     @my-org/security-team


20. What is the difference between branch protection rules and rulesets?

Branch protection rules protect branches using repository-level or organization-level settings.

Rulesets provide more centralized governance and can target branches or tags across repositories, with additional enforcement and bypass controls.

21. How do you enforce pull request approvals?

Configure branch protection or rulesets to:
- Require at least two approvals.
- Require CODEOWNERS review.
- Dismiss stale approvals after new commits.
- Require successful status checks.
- Require conversation resolution.
22. How do you secure GitHub Actions workflows?

Important security practices:
- Use least-privilege GITHUB_TOKEN permissions.
- Pin third-party actions to full commit SHAs.
- Store credentials in GitHub Secrets.
- Avoid exposing secrets in logs.
- Use environment protection rules.
- Restrict workflow permissions.
- Avoid executing untrusted PR code with privileged secrets.
23. What is GITHUB_TOKEN?

It is an automatically generated token available to GitHub Actions workflows.

It allows workflows to interact with GitHub APIs and repository resources.

Example:
permissions:
  contents: read
  pull-requests: write


Always grant only the permissions required.

24. What is OIDC in GitHub Actions?

OpenID Connect allows GitHub Actions to authenticate with cloud providers without storing long-lived cloud credentials as GitHub secrets.

For example:

GitHub Actions → OIDC token → AWS IAM role → AWS resources.

This improves credential security.

25. What is the difference between GitHub Secrets and Environment Secrets?
- Repository secrets: Available to workflows in a particular repository.
- Organization secrets: Can be shared with selected repositories.
- Environment secrets: Associated with deployment environments such as development, staging, and production.
Environment protection rules can require approvals before deployment.

Section 4: Dependabot, Renovate and CodeQL (Questions 26–33)
26. What is Dependabot?

Dependabot is GitHub's automated dependency management tool.

It can:
- Detect outdated dependencies.
- Identify vulnerable dependencies.
- Create pull requests to update packages.
- Update GitHub Actions versions.
27. What is the difference between Dependabot and Renovate?
Dependabot	Renovate
Native GitHub integration	Third-party automation tool
Simple configuration	Highly customizable
GitHub ecosystem focused	Supports many ecosystems
Dependabot alerts and updates	Advanced grouping and scheduling
YAML configuration	JSON/JSON5 configuration

28. How do you configure Dependabot?

Create:

.github/dependabot.yml

Example:
version: 2

updates:
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"

  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"


29. What is CodeQL?

CodeQL is GitHub's code analysis engine used for static application security testing (SAST).

It analyzes source code to identify security vulnerabilities such as:
- SQL injection.
- Cross-site scripting.
- Insecure data handling.
- Potential code execution vulnerabilities.
30. How do you integrate CodeQL into GitHub Actions?

Example:
name: CodeQL

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  analyze:
    runs-on: ubuntu-latest

    permissions:
      security-events: write
      contents: read
      actions: read

    steps:
      - uses: actions/checkout@v4

      - uses: github/codeql-action/init@v3
        with:
          languages: python

      - uses: github/codeql-action/analyze@v3


31. What is the difference between SAST and DAST?
- SAST: Analyzes source code without executing the application.
- DAST: Tests a running application to identify security vulnerabilities.
32. What will you do if Dependabot identifies a critical vulnerability?

My approach:
1. Identify the vulnerable package and affected version.
2. Review the vulnerability advisory.
3. Check the patched version.
4. Update the dependency.
5. Run unit and integration tests.
6. Perform security scanning.
7. Raise a PR.
8. Merge after required approvals and validation.
For critical vulnerabilities, prioritize remediation according to organizational security SLAs.

33. How do you manage dependency conflicts during automated updates?
- Review package compatibility.
- Check dependency constraints.
- Update related dependencies together when necessary.
- Use lock files.
- Run automated tests.
- Pin compatible versions.
- Configure Dependabot or Renovate grouping where appropriate.

Section 5: Python Package Build and PyPI Publishing (Questions 34–40)
34. How do you build a Python package?

Common tools:
- setuptools
- build
- twine
- wheel
Example:
python -m pip install --upgrade build
python -m build


This generates distribution files inside the dist/ directory.

Usually:
- .whl – Wheel distribution.
- .tar.gz – Source distribution.
35. How do you publish a Python package to PyPI?

Typical process:
1. Build the package.
2. Validate package metadata.
3. Upload to TestPyPI.
4. Validate installation.
5. Publish to production PyPI.
Example:
python -m pip install --upgrade twine
python -m twine check dist/*
python -m twine upload dist/*


For production, prefer PyPI Trusted Publishing through OIDC rather than long-lived API tokens.

36. What is the difference between PyPI and TestPyPI?
- PyPI: Official Python package repository.
- TestPyPI: Testing environment for validating package publishing and installation.
37. What is semantic versioning?

Semantic versioning follows:

MAJOR.MINOR.PATCH

Example: 2.4.1
- MAJOR: Breaking changes.
- MINOR: Backward-compatible new features.
- PATCH: Backward-compatible bug fixes.
38. How do you automate package versioning?

You can use:
- Git tags.
- Release workflows.
- Semantic-release.
- Python versioning tools.
- GitHub Releases.
A release pipeline can build, test, tag, and publish packages automatically.

39. How do you publish a package to an internal Python repository?

Common internal repositories:
- JFrog Artifactory.
- Azure Artifacts.
- AWS CodeArtifact.
- Nexus Repository.
Configure the repository URL and authenticate using securely managed credentials or supported identity federation.

40. What is the difference between requirements.txt and pyproject.toml?
- requirements.txt: Primarily used to specify dependencies for installation.
- pyproject.toml: Modern Python project configuration file that defines build systems, project metadata, dependencies, and tool configurations.

Section 6: Test Reporting, CI/CD Troubleshooting and Repository Modernization (Questions 41–50)
41. What is EnricoMi Test Results?

EnricoMi Test Results is a GitHub Action used to publish test results in pull requests and workflow runs.

It supports test report formats such as JUnit XML.

Example:
- name: Run pytest
  run: |
    pytest --junitxml=test-results.xml

- name: Publish test results
  uses: EnricoMi/publish-unit-test-result-action@v2
  if: always()
  with:
    files: test-results.xml


42. How do you generate JUnit test reports in Python?

Using pytest:
pytest --junitxml=report.xml


The generated XML file can be consumed by GitHub test reporting actions.

43. What is the difference between artifacts and cache in GitHub Actions?
Artifacts	Cache
Stores workflow outputs	Stores reusable dependencies
Used to share build outputs	Used to speed up workflows
Can download after workflow completion	Restored in future runs
Example: test reports, packages	Example: pip cache

44. How do you optimize GitHub Actions pipelines?
- Enable dependency caching.
- Use matrix builds where appropriate.
- Avoid unnecessary workflow triggers.
- Use reusable workflows.
- Run independent jobs in parallel.
- Use conditional execution.
- Avoid repeated dependency installations.
- Use appropriate runners.
45. A GitHub Actions workflow suddenly starts failing. How will you troubleshoot it?

This is a very important scenario question.

My approach:
1. Identify the first failing step.
2. Check whether there was a recent code change.
3. Check dependency and action version changes.
4. Verify runner environment and Python version.
5. Validate secrets and permissions.
6. Check external service availability.
7. Reproduce locally.
8. Fix, rerun, and document the root cause.
46. How would you upgrade Python from 3.9 to 3.12 across multiple repositories?

My approach:
1. Identify repositories using Python 3.9.
2. Review dependencies and compatibility.
3. Update pyproject.toml and requirements files.
4. Update GitHub Actions Python versions.
5. Update Dockerfiles if applicable.
6. Test against Python 3.12.
7. Fix deprecated APIs and incompatible packages.
8. Run security and quality scans.
9. Raise PRs.
10. Monitor deployment and application stability.
47. What is repository modernization?

Repository modernization means improving existing repositories to follow current development, security, and automation standards.

It includes:
- Migrating old workflows to reusable workflows.
- Upgrading Python versions.
- Automating dependency updates.
- Implementing CodeQL.
- Adding branch protection.
- Standardizing release pipelines.
- Improving test reporting.
- Removing deprecated actions.
48. You have 100 repositories with different CI/CD pipelines. How would you standardize them?

This is a very likely interview question.

I would follow this approach:
1. Perform an audit of all repositories.
2. Categorize them by language and build requirements.
3. Identify common workflow patterns.
4. Develop reusable workflows.
5. Create composite actions.
6. Create standardized workflow templates.
7. Introduce security and governance policies.
8. Roll out changes in phases.
9. Monitor adoption and failures.
I would avoid changing all 100 repositories at once. I would first pilot the solution on a few repositories.

49. How would you handle a situation where a dependency update PR breaks the application?

I would:
1. Analyze the dependency change.
2. Identify breaking changes.
3. Review release notes.
4. Reproduce the issue.
5. Check compatibility with other dependencies.
6. Pin or revert to the last known working version if necessary.
7. Fix the compatibility issue.
8. Add regression tests.
9. Merge the update only after validation.
50. Design an end-to-end GitHub Actions CI/CD pipeline for a Python application.

This is probably one of the most important questions for this JD.

A good pipeline should contain:
End-to-end Python CI/CD architecture
Developer creates Pull Request
Push / pull_request trigger

Code checkout and Python setup
Install dependencies and restore cache

Unit tests
Pytest + JUnit XML

Code quality
Linting and formatting

CodeQL
Security scanning

Dependency scan
Dependabot / vulnerability checks



Publish test reports and validate checks
PR status checks and artifact upload

Merge to main and create release
Semantic versioning and package build

Publish Python package
PyPI / internal repository using secure authentication

A strong interview answer:

"I would design a reusable GitHub Actions-based pipeline. Whenever a developer creates a pull request, the workflow checks out the code, sets up the required Python version, installs dependencies, runs linting and unit tests, performs CodeQL analysis, and generates JUnit test reports.

Once all required checks pass and the pull request receives the necessary approvals, the changes can be merged. On a release tag, a separate workflow builds the Python package, validates the distribution, and publishes it to PyPI or an internal package repository using secure authentication.

I would use reusable workflows and composite actions to maintain consistency across multiple repositories."