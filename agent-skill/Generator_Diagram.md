# Generator design diagram

Design and diagram by the Codex Student Proxy AI under the student's confirmed substitution instruction. The supplied assignment says the diagram must be self-drawn. The course exception should accompany this artifact if the grader requests it.

```mermaid
flowchart TD
    A[API specification and functional requirements] --> B[Extract selected endpoint and requirements]
    B --> C[Separate explicit rules, examples and unknowns]
    C --> D[Domain and boundary cases]
    C --> E[State and guard cases]
    C --> F[Response shape and metadata observations]
    C --> G[Defensive source reviews]
    D --> H[Attach fixtures, sources and oracles]
    E --> H
    F --> H
    G --> H
    H --> I[Validate structure and exact duplicates]
    I --> J[Independently review each candidate]
    J --> K[Export originals, corrections and reviewed cases]
```
