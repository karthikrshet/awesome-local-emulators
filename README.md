# Awesome Local Emulators [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools that run clouds, databases, payment gateways, mail servers, AI APIs and whole computers on your own machine.

[![GitHub stars](https://img.shields.io/github/stars/karthikrshet/awesome-local-emulators?style=flat)](https://github.com/karthikrshet/awesome-local-emulators/stargazers) [![Last commit](https://img.shields.io/github/last-commit/karthikrshet/awesome-local-emulators)](https://github.com/karthikrshet/awesome-local-emulators/commits) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Testing against a real service costs money, needs keys and breaks without internet. The tools here give you a copy that runs on your laptop or in your CI job. Some copy the whole service, some copy the part that you need for a test, and some run the real software in a container.

**112 hand-picked projects**, checked every week for dead links, archived projects and missing licences. If this list saves you time, star it so other developers can find it too.

## Contents

- [Most Starred](#most-starred)
- [How to Choose](#how-to-choose)
- [Cloud Platforms](#cloud-platforms)
- [Object Storage](#object-storage)
- [Databases](#databases)
- [Real Services in Containers](#real-services-in-containers)
- [Payments](#payments)
- [Other SaaS APIs](#other-saas-apis)
- [Email](#email)
- [Logins and Identity](#logins-and-identity)
- [HTTP and gRPC Mocking](#http-and-grpc-mocking)
- [Webhooks, Queues and Networks](#webhooks-queues-and-networks)
- [AI Models and AI APIs](#ai-models-and-ai-apis)
- [Blockchain](#blockchain)
- [CI and Kubernetes](#ci-and-kubernetes)
- [Computers, Phones and Boards](#computers-phones-and-boards)
- [Related Lists](#related-lists)
- [More Awesome Lists](#more-awesome-lists)
- [Contributing](#contributing)

## Most Starred

The ten projects in this list with the most stars on GitHub. This table updates itself every week.

<!-- stars:start -->
| Project | Stars | What it does |
|---|---|---|
| [ollama](https://github.com/ollama/ollama) | 192.2k | Downloads and runs open models on your computer, with an API. |
| [scrcpy](https://github.com/Genymobile/scrcpy) | 160.0k | Shows and controls an Android phone from your computer. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | 141.6k | Runs language models in C and C++ on normal hardware, with an OpenAI-style server. |
| [supabase](https://github.com/supabase/supabase) | 116.8k | Postgres development platform that you can run on your own machine. |
| [gpt4all](https://github.com/nomic-ai/gpt4all) | 77.3k | Desktop app and Python library for running language models on a laptop. |
| [json-server](https://github.com/typicode/json-server) | 75.7k | Turns a JSON file into a REST API. |
| [act](https://github.com/nektos/act) | 73.1k | Runs your GitHub Actions locally. |
| [appwrite](https://github.com/appwrite/appwrite) | 59.7k | Backend platform with logins, databases, storage and functions that you can host yourself. |
| [windows](https://github.com/dockur/windows) | 54.7k | Runs Windows in a Docker container that you open in the browser. |
| [LocalAI](https://github.com/mudler/LocalAI) | 51.3k | Local server with the OpenAI API for text, images and speech. |
<!-- stars:end -->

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

## Object Storage

Servers that speak the S3 or Google Cloud Storage API.

- [S3Mock](https://github.com/adobe/S3Mock) - Small server with a subset of the Amazon S3 API for integration tests.
- [gofakes3](https://github.com/johannesboyne/gofakes3) - Fake S3 server and testing library in Go.
- [s3proxy](https://github.com/gaul/s3proxy) - Answers S3 requests from a local folder or from another storage service.
- [fake-gcs-server](https://github.com/fsouza/fake-gcs-server) - Emulator for the Google Cloud Storage API, as a Go library or a Docker image.
- [seaweedfs](https://github.com/seaweedfs/seaweedfs) - Distributed file system with an S3 API that also runs on one machine.
- [rustfs](https://github.com/rustfs/rustfs) - Object storage written in Rust with an S3 API.

**[Back to top](#contents)**

## Databases

In-memory, embedded and emulated databases.

- [pglite](https://github.com/electric-sql/pglite) - Postgres compiled to WebAssembly, for Node.js and the browser.
- [pg-mem](https://github.com/oguimbal/pg-mem) - In-memory emulation of Postgres for JavaScript tests.
- [embedded-postgres](https://github.com/zonkyio/embedded-postgres) - Starts a real Postgres server inside Java tests, without Docker.
- [embedded-postgres](https://github.com/fergusstrange/embedded-postgres) - Runs a real Postgres server from Go tests, with its own database for each test.
- [duckdb](https://github.com/duckdb/duckdb) - Analytical database that runs inside your program, without a server.
- [mongodb-memory-server](https://github.com/typegoose/mongodb-memory-server) - Starts a real MongoDB server from Node.js that keeps its data in memory.
- [redis-memory-server](https://github.com/mhassan1/redis-memory-server) - Starts a real Redis server from Node.js for tests.
- [miniredis](https://github.com/alicebob/miniredis) - Redis test server written in Go, for Go tests.
- [fakeredis-py](https://github.com/cunla/fakeredis-py) - Redis in pure Python, without a server.
- [ioredis-mock](https://github.com/stipsan/ioredis-mock) - In-memory stand-in for the ioredis client.
- [dynalite](https://github.com/architect/dynalite) - Implementation of Amazon DynamoDB on top of LevelDB.
- [bigquery-emulator](https://github.com/goccy/bigquery-emulator) - Server that answers Google BigQuery requests on your machine.
- [cloud-spanner-emulator](https://github.com/GoogleCloudPlatform/cloud-spanner-emulator) - Emulator for Google Cloud Spanner.
- [fakesnow](https://github.com/tekumara/fakesnow) - Runs and mocks Snowflake databases locally.

**[Back to top](#contents)**

## Real Services in Containers

The real software, started and cleaned up for you.

- [compose](https://github.com/docker/compose) - Starts several containers together from one file.
- [awesome-compose](https://github.com/docker/awesome-compose) - Ready Compose files for common combinations of services.
- [testcontainers-java](https://github.com/testcontainers/testcontainers-java) - Throwaway databases, browsers and other containers for JUnit tests.
- [testcontainers-node](https://github.com/testcontainers/testcontainers-node) - Throwaway containers for tests in Node.js.
- [testcontainers-python](https://github.com/testcontainers/testcontainers-python) - Throwaway containers for tests in Python.
- [testcontainers-go](https://github.com/testcontainers/testcontainers-go) - Throwaway containers for tests in Go.
- [podman](https://github.com/podman-container-tools/podman) - Runs containers and pods without a background service.

**[Back to top](#contents)**

## Payments

Payment gateways that never move money.

- [SandPay](https://github.com/karthikrshet/SandPay) - Runs 15 payment gateways on localhost, from Razorpay and PhonePe to Stripe and PayPal.
- [localpay](https://github.com/karthikrshet/localpay) - Emulator of the Razorpay API with a test checkout, signed webhooks and failure scenarios.
- [stripe-mock](https://github.com/stripe/stripe-mock) - Mock server from Stripe that checks your requests against the real API description.
- [localstripe](https://github.com/adrienverge/localstripe) - Fake Stripe server that remembers what you did, for tests.

**[Back to top](#contents)**

## Other SaaS APIs

Local copies of the services that apps depend on.

- [emulate](https://github.com/vercel-labs/emulate) - Local stand-ins for services such as Vercel, GitHub, Google and Slack.
- [api-emulator](https://github.com/jsj/api-emulator) - Local copies of several APIs with data that you can seed and reset.

**[Back to top](#contents)**

## Email

Catch every email before it reaches a person.

- [mailpit](https://github.com/axllent/mailpit) - Test mail server with a web page and an API to look at each message.
- [maildev](https://github.com/maildev/maildev) - SMTP server with a web page for testing the emails of your project.
- [smtp4dev](https://github.com/smtp4dev/smtp4dev) - Fake SMTP server for Windows, Linux, macOS and Docker.
- [greenmail](https://github.com/greenmail-mail-test/greenmail) - Mail server for Java tests that can send, receive and check messages.
- [mailcatcher](https://github.com/sj26/mailcatcher) - Catches every message sent to it and shows it in a web page.
- [inbucket](https://github.com/inbucket/inbucket) - Accepts mail for any address and shows it on the web, over REST and over POP3.
- [fake-smtp-server](https://github.com/gessnerfl/fake-smtp-server) - SMTP server that stores mail in memory and shows it in a web page.

**[Back to top](#contents)**

## Logins and Identity

Login servers that accept test users.

- [mock-oauth2-server](https://github.com/navikt/mock-oauth2-server) - OAuth2 and OpenID Connect server for JVM tests and Docker Compose.
- [oauth2-mock-server](https://github.com/axa-group/oauth2-mock-server) - OAuth 2 server for development and tests in Node.js.
- [oidc-server-mock](https://github.com/Soluto/oidc-server-mock) - OpenID Connect server with users and clients that you set in a file.
- [oidc-provider-mock](https://github.com/geigerzaehler/oidc-provider-mock) - OpenID provider in Python for testing a login.
- [cognito-local](https://github.com/jagregory/cognito-local) - Offline emulator for Amazon Cognito.
- [glauth](https://github.com/glauth/glauth) - Small LDAP server for development, home use and CI.

**[Back to top](#contents)**

## HTTP and gRPC Mocking

Build a stand-in for any API.

- [wiremock](https://github.com/wiremock/wiremock) - Mocks HTTP APIs with rules that you write in Java or JSON.
- [WireMock.Net](https://github.com/wiremock/WireMock.Net) - WireMock for .NET.
- [mockserver-monorepo](https://github.com/mock-server/mockserver-monorepo) - Mocks, records and disturbs the HTTP services that your app talks to.
- [msw](https://github.com/mswjs/msw) - Mocks API calls in the browser and in Node.js without changing your code.
- [mockoon](https://github.com/mockoon/mockoon) - Desktop app and command line tool for making mock APIs.
- [json-server](https://github.com/typicode/json-server) - Turns a JSON file into a REST API.
- [prism](https://github.com/stoplightio/prism) - Makes a mock server from an OpenAPI file.
- [microcks](https://github.com/microcks/microcks) - Makes mocks and tests from OpenAPI, AsyncAPI, gRPC, GraphQL and Postman files.
- [hoverfly](https://github.com/SpectoLabs/hoverfly) - Records real API traffic and plays it back.
- [mountebank](https://github.com/mountebank-testing/mountebank) - Test doubles for services over several network protocols.
- [mockttp](https://github.com/httptoolkit/mockttp) - Intercepts and changes HTTP requests in JavaScript tests.
- [nock](https://github.com/nock/nock) - Mocks HTTP requests in Node.js tests.
- [api-simulator](https://github.com/counterfact/api-simulator) - Counterfact, a mock server from an OpenAPI file, with answers that you change in TypeScript.
- [smocker](https://github.com/smocker-dev/smocker) - HTTP mock server with a web page and mocks in YAML.
- [go-httpbin](https://github.com/mccutchen/go-httpbin) - Server that sends back your request, for testing HTTP clients.
- [gripmock](https://github.com/bavix/gripmock) - Mock server for gRPC services.

**[Back to top](#contents)**

## Webhooks, Queues and Networks

Receive callbacks, send messages and break the connection on purpose.

- [webhook.site](https://github.com/webhooksite/webhook.site) - Gives you an address that shows every request sent to it.
- [webhook-tester](https://github.com/tarampampam/webhook-tester) - Shows incoming webhooks and lets you choose the answer.
- [elasticmq](https://github.com/softwaremill/elasticmq) - Message queue in memory with the Amazon SQS API.
- [goaws](https://github.com/Admiral-Piett/goaws) - Local copy of Amazon SQS and SNS.
- [nats-server](https://github.com/nats-io/nats-server) - Small messaging server that starts from one file.
- [toxiproxy](https://github.com/Shopify/toxiproxy) - Adds delays, timeouts and lost connections between your app and a service.
- [k6](https://github.com/grafana/k6) - Sends load to your local service from a script.

**[Back to top](#contents)**

## AI Models and AI APIs

Run a model yourself, or replace the AI with fixed answers.

- [ollama](https://github.com/ollama/ollama) - Downloads and runs open models on your computer, with an API.
- [llama.cpp](https://github.com/ggml-org/llama.cpp) - Runs language models in C and C++ on normal hardware, with an OpenAI-style server.
- [LocalAI](https://github.com/mudler/LocalAI) - Local server with the OpenAI API for text, images and speech.
- [jan](https://github.com/janhq/jan) - Desktop app for running language models offline.
- [gpt4all](https://github.com/nomic-ai/gpt4all) - Desktop app and Python library for running language models on a laptop.
- [aimock](https://github.com/CopilotKit/aimock) - Mock server for AI apps with fixed answers for many providers and protocols.
- [llm-mock](https://github.com/piyook/llm-mock) - Local server that answers like the OpenAI, Anthropic and Gemini APIs.
- [mock-llm](https://github.com/dwmkerr/mock-llm) - Mocks OpenAI, MCP and A2A answers from a YAML file.
- [mock-openai-api](https://github.com/zerob13/mock-openai-api) - Records AI answers and plays them back in the OpenAI and Anthropic formats.
- [llm-d-inference-sim](https://github.com/llm-d/llm-d-inference-sim) - Behaves like a vLLM server without a GPU or a model.

**[Back to top](#contents)**

## Blockchain

Test networks on your machine.

- [foundry](https://github.com/foundry-rs/foundry) - Ethereum toolkit with Anvil, a fast local node.
- [hardhat](https://github.com/NomicFoundation/hardhat) - Ethereum development environment for running and testing contracts.
- [surfpool](https://github.com/solana-foundation/surfpool) - Local Solana network that can read the state of the main network.

**[Back to top](#contents)**

## CI and Kubernetes

Pipelines and clusters without a cloud account.

- [act](https://github.com/nektos/act) - Runs your GitHub Actions locally.
- [gitlab-ci-local](https://github.com/firecow/gitlab-ci-local) - Runs GitLab pipelines locally.
- [minikube](https://github.com/kubernetes/minikube) - Runs a Kubernetes cluster on your computer.
- [kind](https://github.com/kubernetes-sigs/kind) - Runs Kubernetes clusters with Docker containers as nodes.
- [k3s](https://github.com/k3s-io/k3s) - Small Kubernetes in one file.
- [k3d](https://github.com/k3d-io/k3d) - Runs k3s clusters in Docker.
- [kwok](https://github.com/kubernetes-sigs/kwok) - Simulates thousands of Kubernetes nodes without running them.

**[Back to top](#contents)**

## Computers, Phones and Boards

Whole machines in software.

- [qemu](https://github.com/qemu/qemu) - Emulates complete computers with many kinds of processors.
- [v86](https://github.com/copy/v86) - Emulates a PC inside the browser.
- [windows](https://github.com/dockur/windows) - Runs Windows in a Docker container that you open in the browser.
- [quickemu](https://github.com/quickemu-project/quickemu) - Creates Linux, macOS and Windows virtual machines with few commands.
- [UTM](https://github.com/utmapp/UTM) - Virtual machines for Mac, iPhone and iPad.
- [lima](https://github.com/lima-vm/lima) - Linux virtual machines for macOS with shared folders.
- [colima](https://github.com/abiosoft/colima) - Container runtimes for macOS and Linux with little setup.
- [scrcpy](https://github.com/Genymobile/scrcpy) - Shows and controls an Android phone from your computer.
- [android-emulator-container-scripts](https://github.com/google/android-emulator-container-scripts) - Runs the Android emulator in Docker.
- [renode](https://github.com/renode/renode) - Simulates boards and networks of embedded devices.

**[Back to top](#contents)**

## Related Lists

- [awesome-localstack](https://github.com/localstack/awesome-localstack) - Tools and articles about LocalStack.

**[Back to top](#contents)**

## More Awesome Lists

Other curated lists from the same maintainer:

- [Awesome Tech Jobs India](https://github.com/karthikrshet/awesome-tech-jobs-india) - open AI, data and software jobs in India, updated every day.
- [Awesome Open Source Projects](https://github.com/karthikrshet/awesome-open-source-projects) - open source projects by the curator and by anyone who adds one.
- [Awesome Final Year Projects](https://github.com/karthikrshet/awesome-final-year-projects) - projects that computer science students can run, study and build on.
- [Awesome Indian Language AI](https://github.com/karthikrshet/awesome-indian-language-ai) - speech, translation and language model tools for Indian languages.
- [Awesome MCP Security](https://github.com/karthikrshet/awesome-mcp-security) - scanners, gateways and guardrails for MCP servers and AI agents.
- [Awesome AI Agent Reliability](https://github.com/karthikrshet/awesome-ai-agent-reliability) - open-source tools for making AI agents reliable in production.
- [Awesome Claude Skills](https://github.com/karthikrshet/awesome-claude-skills) - Claude skills, Claude Code plugins and agent skills.
- [Awesome Coding Agents](https://github.com/karthikrshet/awesome-coding-agents) - open-source AI coding agents and the tools around them.
- [Awesome Indian Payments](https://github.com/karthikrshet/awesome-indian-payments) - open-source SDKs and tools for building payments in India.

**[Back to top](#contents)**

## Contributing

Do you know a project that belongs here, or did you make one? Add it in five steps:

1. Star this repository, and please follow the author, [karthikrshet](https://github.com/karthikrshet).
2. [Open README.md for editing](https://github.com/karthikrshet/awesome-local-emulators/edit/main/README.md). GitHub makes a copy for you.
3. Go to the section that fits, and add one line at the end of it:

   ```
   - [repo-name](https://github.com/owner/repo-name) - One sentence on what it does, ending with a period.
   ```

4. Press **Commit changes**, then **Propose changes**, then **Create pull request**. Use the title `Add repo-name`.
5. Wait for the check. It tells you if something needs a fix.

You do not need to change the number of projects or the star table, because they update themselves. The [contributing guide](CONTRIBUTING.md) has the rules and the steps for the command line.

**The rules in short**

- Open source, maintained, and the install steps work.
- The line is true, and it says if an account, a payment or a hosted service is needed.
- Safe: no malware, no hidden instructions and no secret data collection.
- Say if the project is yours.
- No spam, no fake stars and no paid places. The [GitHub rules](CONTRIBUTING.md#github-rules) apply to everyone.

Found a broken link or an archived project? [Open an issue](https://github.com/karthikrshet/awesome-local-emulators/issues/new/choose).

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](LICENSE)

Curated by [Karthik Rajesh Shet](https://github.com/karthikrshet) ([karthikshet.com](https://karthikshet.com)). The list includes some of his own projects. To the extent possible under law, the curator has waived all copyright to this list.
