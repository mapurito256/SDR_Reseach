# Audit Checklist

## Contents

1. [README features and capabilities](#1-readme-features-and-capabilities)
2. [Public interfaces and contracts](#2-public-interfaces-and-contracts)
3. [Configuration and environment variables](#3-configuration-and-environment-variables)
4. [Security and permissions](#4-security-and-permissions)
5. [Run commands and scripts](#5-run-commands-and-scripts)
6. [Views and module behavior](#6-views-and-module-behavior)
7. [Testing and quality assurance](#7-testing-and-quality-assurance)
8. [Terminology and naming](#8-terminology-and-naming)

---

## 1. README features and capabilities

- [ ] Does every feature/capability in the README have a clear implementation or entry point?
- [ ] Are any retired or hidden features still described in the README?
- [ ] Do the platforms/protocols/formats the docs claim to support match what the code actually supports?
- [ ] Do version numbers and dependency versions match package.json/requirements.txt?
- [ ] Does the architecture diagram reflect the current directory structure?

## 2. Public interfaces and contracts

- [ ] Do the API examples, parameters and return values in the docs match the OpenAPI/proto/schema/TS types?
- [ ] Do the endpoints/methods the docs claim exist actually exist in the code?
- [ ] Are there new interfaces in the code that the docs have not yet covered?
- [ ] Are request/response field names consistent?
- [ ] Are required/optional parameters marked correctly?
- [ ] Do default values match the implementation?
- [ ] Are error codes/status codes fully listed?

## 3. Configuration and environment variables

- [ ] Do the environment variable names in the docs match the ones the code reads?
- [ ] Do documented environment variable defaults match the code's fallbacks?
- [ ] Are required environment variables marked correctly?
- [ ] Do the feature flags actually exist in the code?
- [ ] Are configuration file paths correct?
- [ ] Are configuration value types (string/number/boolean) correct?

## 4. Security and permissions

- [ ] Does the authentication method match the implementation (JWT/Session/OAuth)?
- [ ] Do role/permission/scope definitions match the checking logic in the code?
- [ ] Are security settings such as sandbox/contextIsolation enabled as documented?
- [ ] Is encryption/HTTPS configured as documented?
- [ ] Does the CORS policy match the documentation?
- [ ] Does the CSP policy match the documentation?

## 5. Run commands and scripts

- [ ] Do the start commands match the package.json scripts?
- [ ] Do the build commands run successfully?
- [ ] Do the test commands match the test framework configuration?
- [ ] Do the deployment commands match the CI/CD configuration?
- [ ] Do the "Quick start" steps work end to end in one go?
- [ ] Do the docs reference scripts or directories that have been removed?
- [ ] Are the dependency installation commands correct?

## 6. Views and module behavior

- [ ] Does every key page/module described in the docs have a corresponding component?
- [ ] Do the buttons/toggles/options mentioned in the docs actually exist?
- [ ] Does component behavior match the documentation?
- [ ] Do route paths match the documentation?
- [ ] Do screenshots reflect the current UI?

## 7. Testing and quality assurance

- [ ] Does the test framework match what the docs describe?
- [ ] Do the test commands run successfully?
- [ ] Does the coverage configuration match what the docs claim?
- [ ] Does the CI pipeline match what the docs describe?

## 8. Terminology and naming

- [ ] Are type/enum/module names consistent with the wording in the docs?
- [ ] Does each status enum value map one-to-one to its description in the docs?
- [ ] Does the example code compile/run?
- [ ] Have any referenced functions/types/modules been renamed or moved?
- [ ] Are links valid (no 404s)?

---

## Project-type-specific checks

### Electron projects

- [ ] Do the main/renderer process boundaries match the documentation?
- [ ] Does the API exposed by the preload script match the documentation?
- [ ] Are contextIsolation/nodeIntegration set as documented?
- [ ] Do IPC channel names match the documentation?
- [ ] Does the window configuration match the documentation?

### Web frontend projects

- [ ] Does the routing configuration match the documentation?
- [ ] Does the state management approach match the documentation?
- [ ] Does the component library version match the documentation?
- [ ] Does the build output directory match the documentation?

### Backend API projects

- [ ] Does the middleware order match the documentation?
- [ ] Does the database schema match the documentation?
- [ ] Does the caching strategy match the documentation?
- [ ] Does the rate-limiting configuration match the documentation?

### CLI tool projects

- [ ] Do command names match the documentation?
- [ ] Do options/arguments match the documentation?
- [ ] Does the output format match the documentation examples?
- [ ] Do exit codes match the documentation?
