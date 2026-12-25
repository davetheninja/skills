# The comment check

[no-comments](no-comments) holds [ast-grep](https://ast-grep.github.io) rules that reject every comment, each with a test. They cover Bash, CSS, Go, HTML, JavaScript, Python, TypeScript, TSX and YAML.

## Add it to a repo

1. Copy `sgconfig.yml`, and the rules and tests for the languages the repo uses. If the repo already has an `sgconfig.yml`, put the files in the folders it names.
2. For a language with no rule here, copy the closest rule and its test, then change the `id` and `language`. Allow only directives the language cannot work without, as the Go rule does for `//go:build`.
3. Add `ignores` to a rule for generated and vendored files.
4. Pin ast-grep the way the repo pins its other tools.
5. Run these from a `just` recipe that CI calls too:

   ```sh
   ast-grep scan --no-ignore hidden
   ast-grep test --skip-snapshot-tests
   ```

6. ast-grep lets a file switch rules off, and cannot read some file types. Search for both as text. Each command must find nothing:

   ```sh
   git grep -nIF --untracked 'ast-grep-ignore' -- ':!*.md'
   git grep -nIE --untracked '^[[:space:]]*#([^!]|$)' -- '*justfile' '*Containerfile' '*Dockerfile' '*.env.example' '*.gitignore' '*.toml'
   ```

   In a script, write the first pattern in two parts, or the script finds itself.

## When the repo already has comments

Remove them all, so that the check can pass. Do it in its own PR, before the one that adds the check, if there are more than a few.

1. Read each comment before you delete it. If it holds a reason the code cannot show, move that to a decision record or `docs/explanation/` first.
2. If it explains what the code does, use a clearer name or a well-named function instead.
3. If it switches off a linter or type checker, fix the cause it hides.
4. Leave generated and vendored files alone, and ignore them in the rules.
5. Run the repo's tests. Removing comments must not change behaviour.
