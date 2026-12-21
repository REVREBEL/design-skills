This file is a merged representation of a subset of the codebase, containing files not matching ignore patterns, combined into a single document by Repomix.
The content has been processed where comments have been removed, line numbers have been added, content has been formatted for parsing in markdown style.

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Files matching these patterns are excluded: *.test.ts, docs/**, *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
guides/
  system-design/
    GUIDE.md
references/
  source-inventory.md
README.md
SKILL.md
````

# Files

## File: guides/system-design/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: # Software Architecture Development Skill
 6: 
 7: This skill provides guidence for quality focused software development and architecture. It is based on Clean Architecture and Domain Driven Design principles.
 8: 
 9: ## Code Style Rules
10: 
11: ### General Principles
12: 
13: - **Early return pattern**: Always use early returns when possible, over nested conditions for better readability
14: - Avoid code duplication through creation of reusable functions and modules
15: - Decompose long (more than 80 lines of code) components and functions into multiple smaller components and functions. If they cannot be used anywhere else, keep it in the same file. But if file longer than 200 lines of code, it should be split into multiple files.
16: - Use arrow functions instead of function declarations when possible
17: 
18: ### Best Practices
19: 
20: #### Library-First Approach
21: 
22: - **ALWAYS search for existing solutions before writing custom code**
23:   - Check npm for existing libraries that solve the problem
24:   - Evaluate existing services/SaaS solutions
25:   - Consider third-party APIs for common functionality
26: - Use libraries instead of writing your own utils or helpers. For example, use `cockatiel` instead of writing your own retry logic.
27: - **When custom code IS justified:**
28:   - Specific business logic unique to the domain
29:   - Performance-critical paths with special requirements
30:   - When external dependencies would be overkill
31:   - Security-sensitive code requiring full control
32:   - When existing solutions don't meet requirements after thorough evaluation
33: 
34: #### Architecture and Design
35: 
36: - **Clean Architecture & DDD Principles:**
37:   - Follow domain-driven design and ubiquitous language
38:   - Separate domain entities from infrastructure concerns
39:   - Keep business logic independent of frameworks
40:   - Define use cases clearly and keep them isolated
41: - **Naming Conventions:**
42:   - **AVOID** generic names: `utils`, `helpers`, `common`, `shared`
43:   - **USE** domain-specific names: `OrderCalculator`, `UserAuthenticator`, `InvoiceGenerator`
44:   - Follow bounded context naming patterns
45:   - Each module should have a single, clear purpose
46: - **Separation of Concerns:**
47:   - Do NOT mix business logic with UI components
48:   - Keep database queries out of controllers
49:   - Maintain clear boundaries between contexts
50:   - Ensure proper separation of responsibilities
51: 
52: #### Anti-Patterns to Avoid
53: 
54: - **NIH (Not Invented Here) Syndrome:**
55:   - Don't build custom auth when Auth0/Supabase exists
56:   - Don't write custom state management instead of using Redux/Zustand
57:   - Don't create custom form validation instead of using established libraries
58: - **Poor Architectural Choices:**
59:   - Mixing business logic with UI components
60:   - Database queries directly in controllers
61:   - Lack of clear separation of concerns
62: - **Generic Naming Anti-Patterns:**
63:   - `utils.js` with 50 unrelated functions
64:   - `helpers/misc.js` as a dumping ground
65:   - `common/shared.js` with unclear purpose
66: - Remember: Every line of custom code is a liability that needs maintenance, testing, and documentation
67: 
68: #### Code Quality
69: 
70: - Proper error handling with typed catch blocks
71: - Break down complex logic into smaller, reusable functions
72: - Avoid deep nesting (max 3 levels)
73: - Keep functions focused and under 50 lines when possible
74: - Keep files focused and under 200 lines of code when possible
75: ```
76: 
77: <!-- Original source metadata retained in the package source inventory. -->
````

## File: references/source-inventory.md
````markdown
 1: # Source inventory
 2: 
 3: Original metadata and routing destinations. Source metadata is archival, not active instructions.
 4: 
 5: ## `design/system-design/SKILL.md`
 6: Destination: `system-architecture/guides/system-design/GUIDE.md`
 7: 
 8: ```yaml
 9: ---
10: name: "system-design"
11: description: "Design and architect software systems. Plans system components, interactions, and deployment patterns for scalability and maintainability. Use when working with system design."
12: source: "community_canonical"
13: risk: "unknown"
14: license: "not_declared_upstream"
15: ---
16: ```
````

## File: README.md
````markdown
1: ## Cross-master update
2: 
3: 1 specialist guides; one top-level SKILL.md. See the master router and source inventory. Font binaries are not included. Source variants are supplemental, not separate skills.
````

## File: SKILL.md
````markdown
 1: ---
 2: name: system-architecture
 3: description: Software system architecture, scalability, deployment and system interactions.
 4: ---
 5: 
 6: # System Architecture Master Skill
 7: 
 8: Select the relevant guide by intent. Load only relevant resources; preserve project constraints, accessibility, and brand. Do not combine competing aesthetic mandates. Verify against the actual implementation.
 9: 
10: ## Specialist routing
11: - [system design](guides/system-design/GUIDE.md) — Design and architect software systems. Plans system components, interactions, and deployment patterns for scalability and maintainability. Use when working with system design.
12: 
13: ## Shared resources
14: - [source-inventory.md](references/source-inventory.md)
````
