# Contributing to Awesome Local Emulators

Thanks for helping make this list better.

## Add a project in the browser

1. Star this repository, then open your pull request. Pull requests are merged only after the star.
2. Search the [README](README.md) to make sure the project is not already listed.
3. [Open README.md for editing](https://github.com/karthikrshet/awesome-local-emulators/edit/main/README.md). GitHub makes a copy of this repository for you.
4. Add one line at the end of the section that fits best, using this format:

   ```
   - [repo-name](https://github.com/owner/repo-name) - One sentence on what it does, ending with a period.
   ```

5. Press **Commit changes**, then **Propose changes**, then **Create pull request**. Use the title `Add repo-name`.
6. Wait for the check. If it is red, open it to read what needs a fix, and edit the file in your copy. The check runs again.

## Add a project from the command line

Fork this repository on GitHub first. Then:

```bash
git clone https://github.com/YOUR-NAME/awesome-local-emulators
cd awesome-local-emulators
git checkout -b add-repo-name
# add one line to README.md
python3 scripts/check_list.py check
git commit -am "Add repo-name"
git push -u origin add-repo-name
```

Open the link that `git push` prints to create the pull request.

## Sections

- Cloud Platforms
- Object Storage
- Databases
- Real Services in Containers
- Payments
- Other SaaS APIs
- Email
- Logins and Identity
- HTTP and gRPC Mocking
- Webhooks, Queues and Networks
- AI Models and AI APIs
- Blockchain
- CI and Kubernetes
- Computers, Phones and Boards

If nothing fits, open an issue and suggest a new section.

## Rules for the line

- Keep the description short and factual. No marketing words like "best" or "revolutionary".
- One project per pull request, so reviews stay quick.
- Tell us in the pull request if the project is yours. That is welcome.
- Leave the number of projects and the star table as they are. They update themselves.

## What gets accepted

- It lets you use or test a service, a device or a system on your own computer.
- It is open source, public and maintained (a change in the last 24 months).
- It has a README that explains what it does and how to install it.
- It works without a paid account, or the description says that it needs one.

## What gets removed

- Archived or abandoned projects.
- Broken links.
- Projects that do not do what their description says.

A check looks at every project once a week and reports these.

## Other ways to help

- [Open an issue](https://github.com/karthikrshet/awesome-local-emulators/issues/new/choose) if a link is broken or a project is archived.
- Suggest a new section if several projects do not fit the current ones.
- Improve a description that is wrong or unclear.
