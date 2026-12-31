# Awesome Local Emulators [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools that run clouds, databases, payment gateways, mail servers, AI APIs and whole computers on your own machine.

[![GitHub stars](https://img.shields.io/github/stars/karthikrshet/awesome-local-emulators?style=flat)](https://github.com/karthikrshet/awesome-local-emulators/stargazers) [![Last commit](https://img.shields.io/github/last-commit/karthikrshet/awesome-local-emulators)](https://github.com/karthikrshet/awesome-local-emulators/commits) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Testing against a real service costs money, needs keys and breaks without internet. The tools here give you a copy that runs on your laptop or in your CI job. Some copy the whole service, some copy the part that you need for a test, and some run the real software in a container.

**13 hand-picked projects**. If this list saves you time, star it so other developers can find it too.

## Contents

- [How to Choose](#how-to-choose)
- [Cloud Platforms](#cloud-platforms)

## How to Choose

- **You need the same behaviour as production:** run the real software in a container, for example with Testcontainers or PGlite.
- **The real service only exists in the cloud:** use an emulator, and test the few calls that matter most against the real one before a release.
- **You only need one answer from an API:** a mock server is enough.
- **Never put real keys in a local copy.** Test values work just as well.

**[Back to top](#contents)**

## Cloud Platforms

Local copies of AWS, Azure, Google Cloud, Cloudflare and app platforms.

- [floci](https://github.com/floci-io/floci) - Local AWS emulator for development, testing and CI that needs no account.
- [ministack](https://github.com/ministackorg/ministack) - Local AWS emulator with more than 60 services on a single port.
- [kumo](https://github.com/sivchari/kumo) - Lightweight AWS service emulator in Go, with optional data on disk.
- [moto](https://github.com/getmoto/moto) - Python library that mocks AWS services in your tests.
- [aws-sam-cli](https://github.com/aws/aws-sam-cli) - Builds and runs AWS Lambda functions and their APIs on your machine.
- [Azurite](https://github.com/Azure/Azurite) - Emulator for Azure Blob, Queue and Table storage.
- [azure-cosmos-db-emulator-docker](https://github.com/Azure/azure-cosmos-db-emulator-docker) - Runs the Azure Cosmos DB emulator as a Docker container.
- [azure-service-bus-emulator-installer](https://github.com/Azure/azure-service-bus-emulator-installer) - Scripts that install and run the Azure Service Bus emulator.
- [firebase-tools](https://github.com/firebase/firebase-tools) - Firebase command line tool, which also starts the local Firebase emulators.
- [workers-sdk](https://github.com/cloudflare/workers-sdk) - Tools for Cloudflare Workers, including the local simulator Miniflare.
- [supabase](https://github.com/supabase/supabase) - Postgres development platform that you can run on your own machine.
- [cli](https://github.com/supabase/cli) - Starts the full Supabase stack locally and manages database migrations.
- [appwrite](https://github.com/appwrite/appwrite) - Backend platform with logins, databases, storage and functions that you can host yourself.

**[Back to top](#contents)**
