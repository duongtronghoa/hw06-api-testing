# Postman features exercised

- Collection format 2.1, three endpoint folders, structured request names and contract references.
- Local environment variables for base URL, disposable user and admin session tokens, and fixture order ID.
- Collection-level pre-request hook to insert and log X-Student-Id.
- Test scripts for status outcomes and six observed-response JSON Schema checks. The schema cases retain observational status because the contract does not provide response schemas.
- Newman data-generated request entries, API authentication with real fixture login, fixture chaining in the harness, repeated requests and source-pinned setup.
- Local readback/verification, automated execution reports and GitHub Actions artifact upload. The workspace also contains importable Postman environment and collection files for manual use.
- Postman Console screenshot, GUI Collection Runner and remote monitors are unverified in this run. The required screenshot is listed in the manual evidence guide.
