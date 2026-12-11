# What Is GitHub? A Beginner's Guide to Its Main Features

## What is GitHub?

**GitHub** is an online platform for hosting and collaborating on projects that use **Git**, a version-control system. Developers use it to store files, track changes, work on separate versions, review contributions, and coordinate tasks.

Git and GitHub are related but different:

- **Git** is software that tracks changes to files. It can be used on your computer without an internet connection.
- **GitHub** is a web-based service that hosts Git repositories and adds collaboration tools such as pull requests, issues, and project planning.

GitHub is widely used for software, but repositories can also contain documentation, datasets, notes, and other files.

## Key Git and GitHub terms

### Repository (repo)

A **repository** is a project's files together with their Git change history. A repository can be public or private, depending on its settings and plan.

### Commit

A **commit** is a saved snapshot of tracked changes, accompanied by a message explaining what changed. Commits form the project's history.

### Branch

A **branch** is a separate line of work in a repository. People commonly create a branch to develop a feature or fix a problem without changing the main branch immediately.

### Main branch

The **main** branch is commonly the project's primary branch, though a repository can use another name. New work is often reviewed before it is added to this branch.

### Clone

To **clone** a repository is to create a local copy of it, including its Git history, on your computer.

### Push and pull

- **Push** sends local commits to a remote repository, such as one hosted on GitHub.
- **Fetch** downloads information about remote changes without integrating them into your current branch.
- **Pull** fetches remote changes and integrates them into the current branch.

### Merge

To **merge** is to combine changes from one branch into another. GitHub can merge a pull request after its changes have been reviewed and checks have passed.

### Fork

A **fork** is a separate GitHub copy of another user's repository under your account or organization. Forks are often used to propose contributions when you do not have direct write access to the original project.

## Main GitHub features

### Code and file browsing

GitHub lets people view repository files and change history in a browser. It can display many common file types, compare changes, and provide tools for navigating code.

### Pull requests

A **pull request (PR)** proposes changes from one branch or repository to another. Contributors and maintainers can:

- Review changed files and leave comments.
- Discuss the proposed change.
- Run automated checks.
- Request updates or approve the change.
- Merge the change when it is ready.

A pull request is a collaboration and review process; creating one does not automatically add the changes to the target branch.

### Issues

**Issues** are used to track work such as bugs, feature requests, questions, or tasks. They can include descriptions, comments, labels, assignees, and milestones, depending on how the repository is configured.

### Discussions

**Discussions** provide a forum for questions, announcements, and open-ended community conversations. They are separate from issues, which are generally used to track actionable work.

### Projects

**GitHub Projects** provides planning tools such as tables and boards for organizing issues, pull requests, and other work. Teams can use it to track progress and priorities.

### Actions

**GitHub Actions** runs automated workflows in response to events, such as a push or pull request. Workflows can be used for tasks such as testing, building, or deploying a project. What can run and available usage depend on repository settings and plan.

### Releases and tags

A **tag** marks a particular point in a repository's history, often a version. A **release** presents a version to users and may include release notes and downloadable files.

### GitHub Pages

**GitHub Pages** can publish a website from a repository. It is commonly used for project documentation, portfolios, and simple static websites. Availability and configuration depend on repository settings and plan.

### Packages

**GitHub Packages** can host software packages alongside source code, allowing projects to publish and use versioned dependencies.

### Codespaces

**GitHub Codespaces** provides a cloud-hosted development environment that can be configured for a repository. It allows a developer to work in a browser or supported editor without setting up the entire environment locally.

### Gists

A **Gist** is a way to share one or more files, such as a code example or note. Gists can be public or secret; a secret gist is not private and can be accessed by anyone who has its URL.

### Organizations and teams

An **organization** is a shared account for a company, group, or community. It can contain repositories and teams, with access managed for its members.

### Security features

GitHub offers security tools that can help identify vulnerable dependencies, risky code patterns, or accidentally exposed secrets. Examples include Dependabot alerts and updates, code scanning, and secret scanning. Availability and behavior vary by feature, repository configuration, and plan; these tools do not replace secure development practices.

## A common collaboration workflow

1. **Create or find a repository** for the project.
2. **Clone** it to your computer, or fork it if you are contributing to a project you do not control.
3. **Create a branch** for your change.
4. **Edit files and make commits** that describe your work.
5. **Push the branch** to GitHub.
6. **Open a pull request** to propose the changes.
7. **Review and update** the pull request based on feedback and automated checks.
8. **Merge** the pull request when it is accepted.

For a solo project, you may work directly in your repository. Branches and pull requests are especially useful when changes need review or multiple people are collaborating.

## Common repository files

- **`README.md`:** Introduces the project and explains how to use or contribute to it.
- **`LICENSE`:** States the terms under which others may use, modify, or distribute the project.
- **`.gitignore`:** Lists files Git should not track, such as local settings, temporary files, or generated output.
- **`CONTRIBUTING.md`:** Explains how people can propose changes to the project.
- **`CODE_OF_CONDUCT.md`:** Describes expected behavior in a community, when the project chooses to include one.

These files are optional, but they help users and contributors understand how a repository works.

## Basic Git commands used with GitHub

These are common examples run in a terminal after Git is installed:

```text
git clone https://github.com/OWNER/REPOSITORY.git
git status
git add .
git commit -m "Describe the change"
git push
git pull
```

`git add .` stages all changes under the current directory, so review `git status` first and avoid staging secrets or unrelated files. The exact commands can differ depending on your branch and repository setup.

## Public and private repositories

- A **public repository** can generally be viewed by anyone.
- A **private repository** is limited to people and services that have been granted access.

Visibility settings do not make it safe to store passwords, API keys, or other credentials in a repository. Secrets should be kept out of committed files and managed using an appropriate secret-storage mechanism.

## What GitHub is not

- GitHub is not Git itself; it hosts Git repositories and adds online services.
- A repository is not automatically a backup strategy. Keep important data backed up appropriately.
- Public code is not automatically open source. A suitable license is needed to grant permissions for reuse.
- A green automated check does not guarantee that software is correct or secure.

## Quick summary

| Term | Meaning |
|---|---|
| Git | Software for tracking file changes |
| GitHub | Online hosting and collaboration platform built around Git |
| Repository | Project files and their version history |
| Commit | Saved set of tracked changes |
| Branch | Separate line of work |
| Pull request | Proposal to review and integrate changes |
| Issue | Record for a bug, task, idea, or question |
| Actions | Automated workflows for a repository |

In short, GitHub helps people store Git projects online, collaborate on changes, review work, automate tasks, and share software and documentation.