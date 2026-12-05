# Security

After the code works, list how it can fail or be abused, and add those cases to the tests.

## Input and output

- Treat all external input as hostile: request data, files, environment variables, and data from other services.
- Use parameterized queries. Never build SQL from strings.
- Never build a shell command from user text. Pass arguments as a list: `subprocess.run(["wc", "-c", name])`, not `os.system(f"wc -c {name}")`.
- Check file paths from users against a base folder, so that `../` cannot leave it.
- Do not send stack traces, debug data, or internal names to the user. Mask or truncate sensitive values in logs and error messages.

## Privilege and defaults

- Give each process and account the least privilege, for the shortest time. Prefer fine-grained permissions over an admin flag.
- Make the secure option the default. Let the user opt into less security, not into more.
- Remove unused endpoints, accounts, and debug switches, because each one is an attack path.

## Secrets and cryptography

- Never commit secrets, keys, or passwords. Read them from the environment or a secret store.
- Encrypt sensitive data at rest and in transit.
- Never write your own cryptography or authentication. Use a vetted library or provider.
- If a dependency that you add or change has a known vulnerability, use a version with the fix.

## Passwords

- Accept long passwords, at least 64 characters, and do not truncate them.
- Allow all characters and allow paste.
- Do not force composition rules or periodic changes, because they make users choose weaker passwords.
- Do not show password hints to users who are not signed in.
