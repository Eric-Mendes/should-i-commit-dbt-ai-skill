# dbt Should I Commit Skill

This skill helps you decide if you should commit your changes in a dbt project. It checks if the modified files form a continuous branch in the data lineage.

## Installation

1.  Make sure you have Python 3 installed.
2.  Make sure you have dbt installed and have a `manifest.json` file in your `target` directory.
3.  Place the `skills` directory and the `skills.sh` file in your dbt project's root directory.
4.  Make the `should-i-commit` script executable:
    ```bash
    chmod +x skills/should-i-commit
    ```

## Usage

To use the skill, run the following command in your terminal:

```bash
./skills/should-i-commit
```

The skill will output one of the following messages:

*   "It's OK to commit." - This means that all the modified files are part of a continuous branch in the data lineage.
*   "The following files should be in a separate commit:" - This means that there are modified files that are not part of the main branch of changes. The output will list the files that should be committed separately.
