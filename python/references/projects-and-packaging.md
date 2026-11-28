# Projects and packaging

- Start with the repository's environment and dependency workflow. If it uses uv, keep the declared Python range, interpreter selection, lockfile, and CI synchronization coherent. Preserve an existing build backend and dependency-group convention. For a new scaffold, choose the layout and minimum tooling based on the app, CLI, or library deliverable.
- Declare supported Python with `requires-python` and separate runtime dependencies, optional extras, and development tooling. Keep package names, import names, entry points, and distribution metadata aligned. Use one version source where practical. Avoid raising the minimum Python version incidentally.
- Use `src/` layout when appropriate to the project and preserve a clean import boundary. Register CLI commands through the established entry point. Verify argument handling and exit statuses, especially with errors and piped output.
- Build the project's wheel and source distribution as applicable. Install the wheel in a clean environment and test public imports, entry points, and packaged resources away from the source directory. Verify supported interpreter versions where changed and inspect generated metadata before release.
- Follow the existing release workflow and publish only to the requested destination. For deployment, run checks using the same Python and dependency resolution as the target environment.

Official reference [Writing pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/).
