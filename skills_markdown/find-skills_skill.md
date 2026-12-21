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
SKILL.md
````

# Files

## File: SKILL.md
````markdown
  1: ---
  2: name: find-skills
  3: description: Helps users discover and install agent skills when they ask questions like "how do I do X", "find a skill for X", "is there a skill that can...", or express interest in extending capabilities. This skill should be used when the user is looking for functionality that might exist as an installable skill.
  4: ---
  5: 
  6: # Find Skills
  7: 
  8: This skill helps you discover and install skills from the open agent skills ecosystem.
  9: 
 10: ## When to Use This Skill
 11: 
 12: Use this skill when the user:
 13: 
 14: - Asks "how do I do X" where X might be a common task with an existing skill
 15: - Says "find a skill for X" or "is there a skill for X"
 16: - Asks "can you do X" where X is a specialized capability
 17: - Expresses interest in extending agent capabilities
 18: - Wants to search for tools, templates, or workflows
 19: - Mentions they wish they had help with a specific domain (design, testing, deployment, etc.)
 20: 
 21: ## What is the Skills CLI?
 22: 
 23: The Skills CLI (`npx skills`) is the package manager for the open agent skills ecosystem. Skills are modular packages that extend agent capabilities with specialized knowledge, workflows, and tools.
 24: 
 25: **Key commands:**
 26: 
 27: - `npx skills find [query] [--owner <owner>]` - Search for skills interactively or by keyword, optionally scoped to a GitHub owner
 28: - `npx skills add <package>` - Install a skill from GitHub or other sources
 29: - `npx skills update` - Update all installed skills
 30: 
 31: **Browse skills at:** https://skills.sh/
 32: 
 33: ## How to Help Users Find Skills
 34: 
 35: ### Step 1: Understand What They Need
 36: 
 37: When a user asks for help with something, identify:
 38: 
 39: 1. The domain (e.g., React, testing, design, deployment)
 40: 2. The specific task (e.g., writing tests, creating animations, reviewing PRs)
 41: 3. Whether this is a common enough task that a skill likely exists
 42: 
 43: ### Step 2: Check the Leaderboard First
 44: 
 45: Before running a CLI search, check the [skills.sh leaderboard](https://skills.sh/) to see if a well-known skill already exists for the domain. The leaderboard ranks skills by total installs, surfacing the most popular and battle-tested options.
 46: 
 47: For example, top skills for web development include:
 48: - `vercel-labs/agent-skills` — React, Next.js, web design (100K+ installs each)
 49: - `anthropics/skills` — Frontend design, document processing (100K+ installs)
 50: 
 51: ### Step 3: Search for Skills
 52: 
 53: If the leaderboard doesn't cover the user's need, run the find command:
 54: 
 55: ```bash
 56: npx skills find [query] [--owner <owner>]
 57: ```
 58: 
 59: For example:
 60: 
 61: - User asks "how do I make my React app faster?" → `npx skills find react performance`
 62: - User asks "can you help me with PR reviews?" → `npx skills find pr review`
 63: - User asks "I need to create a changelog" → `npx skills find changelog`
 64: 
 65: ### Step 4: Verify Quality Before Recommending
 66: 
 67: **Do not recommend a skill based solely on search results.** Always verify:
 68: 
 69: 1. **Install count** — Prefer skills with 1K+ installs. Be cautious with anything under 100.
 70: 2. **Source reputation** — Official sources (`vercel-labs`, `anthropics`, `microsoft`) are more trustworthy than unknown authors.
 71: 3. **GitHub stars** — Check the source repository. A skill from a repo with <100 stars should be treated with skepticism.
 72: 
 73: ### Step 5: Present Options to the User
 74: 
 75: When you find relevant skills, present them to the user with:
 76: 
 77: 1. The skill name and what it does
 78: 2. The install count and source
 79: 3. The install command they can run
 80: 4. A link to learn more at skills.sh
 81: 
 82: Example response:
 83: 
 84: ```
 85: I found a skill that might help! The "react-best-practices" skill provides
 86: React and Next.js performance optimization guidelines from Vercel Engineering.
 87: (185K installs)
 88: 
 89: To install it:
 90: npx skills add vercel-labs/agent-skills@react-best-practices
 91: 
 92: Learn more: https://skills.sh/vercel-labs/agent-skills/react-best-practices
 93: ```
 94: 
 95: ### Step 6: Offer to Install
 96: 
 97: If the user wants to proceed, you can install the skill for them:
 98: 
 99: ```bash
100: npx skills add <owner/repo@skill> -g -y
101: ```
102: 
103: The `-g` flag installs globally (user-level) and `-y` skips confirmation prompts.
104: 
105: ## Common Skill Categories
106: 
107: When searching, consider these common categories:
108: 
109: | Category        | Example Queries                          |
110: | --------------- | ---------------------------------------- |
111: | Web Development | react, nextjs, typescript, css, tailwind |
112: | Testing         | testing, jest, playwright, e2e           |
113: | DevOps          | deploy, docker, kubernetes, ci-cd        |
114: | Documentation   | docs, readme, changelog, api-docs        |
115: | Code Quality    | review, lint, refactor, best-practices   |
116: | Design          | ui, ux, design-system, accessibility     |
117: | Productivity    | workflow, automation, git                |
118: 
119: ## Tips for Effective Searches
120: 
121: 1. **Use specific keywords**: "react testing" is better than just "testing"
122: 2. **Try alternative terms**: If "deploy" doesn't work, try "deployment" or "ci-cd"
123: 3. **Check popular sources**: Many skills come from `vercel-labs/agent-skills` or `ComposioHQ/awesome-claude-skills`
124: 
125: ## When No Skills Are Found
126: 
127: If no relevant skills exist:
128: 
129: 1. Acknowledge that no existing skill was found
130: 2. Offer to help with the task directly using your general capabilities
131: 3. Suggest the user could create their own skill with `npx skills init`
132: 
133: Example:
134: 
135: ```
136: I searched for skills related to "xyz" but didn't find any matches.
137: I can still help you with this task directly! Would you like me to proceed?
138: 
139: If this is something you do often, you could create your own skill:
140: npx skills init my-xyz-skill
141: ```
````
