# CLI Usage Tips

Practical notes on CLI behaviour that isn't obvious from `--help` alone.

- **Required boolean flags** (e.g. `--dry-run`) are simple toggles: present = true, absent = false.
- **Optional boolean flags** (e.g. `--shared`) accept `true` or `false` as a string value, or can be omitted entirely. Omission sends no value and lets the server apply its default — passing `false` explicitly is different from omitting the flag.
- **Nullable fields** can be cleared with `--unset <field>`, which sends `null` instead of omitting the field (e.g. `immichpy shared-links update-shared-link <id> --unset expires-at` removes a link's expiry). Repeat it to clear several fields. Each command's `--help` lists the fields it accepts.
- **JSON flags** (e.g. `--album-users`) expect a valid JSON object string — the value is validated but there is no autocompletion. Run `--help` on the command to see the expected keys.
- Flags that map to an array field can be repeated to pass multiple values (e.g. `--album-users '...' --album-users '...'`). See the [share album example](examples.md#share-an-album-with-multiple-users).
- Every command's `--help` includes a link to the corresponding Immich API documentation page.
- For authentication options and priority, see [Authentication](authentication.md).
