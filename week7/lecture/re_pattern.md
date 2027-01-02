# Regular Expressions (Regexes)

## Core Functions

1. **`re.search(pattern, string, flags=0)`**
   * Searches the string for a match to the pattern.
2. **`re.match(pattern, string, flags=0)`**
   * Matches from the start of the string.
3. **`re.fullmatch(pattern, string, flags=0)`**
   * Matches from the start until the end of the string.
4. **`re.sub(pattern, repl, string, count=0, flags=0)`**
   * Acts like `.replace()` and `.removeprefix()`, but uses `re` patterns.
5. **`re.split(pattern, string, maxsplit=0, flags=0)`**
   * Splits the string using multiple characters/patterns.
6. **`re.findall(pattern, string, flags=0)`**
   * Finds all substrings which have the same pattern across the entire text.

---

## Special Characters & Patterns

| Pattern | Description |
| :--- | :--- |
| `.` | Any character except newline |
| `*` | 0 or more repetitions |
| `+` | 1 or more repetitions |
| `?` | 0 or 1 repetition |
| `{m}` | `m` repetitions |
| `{m,n}` | `m` to `n` repetitions |
| `^` | Matches start of string |
| `$` | Matches end of string (or newline at the end of string) |
| `[]` | Set of characters |
| `[^]` | Complementing the set (characters that we don't want) |
| `\d` | Decimal digit |
| `\D` | **NOT** a decimal digit |
| `\s` | Whitespace character |
| `\S` | **NOT** a whitespace character |
| `\w` | Word character (including numbers and `_`) |
| `\W` | **NOT** a word character |
| `A\|B` | Either `A` or `B` |
| `(...)` | A capturing group |
| `(?:...)` | Non-capturing group |

> **Tip:** To include spaces in a pattern, use `[a-zA-Z0-9_ ]+` or `(\w|\s)+`.

---

## Flags

1. **`re.IGNORECASE`** — Makes matching case-insensitive.
2. **`re.MULTILINE`** — Makes `^` and `$` match at the start/end of each line, not just the whole string.
3. **`re.DOTALL`** — Makes `.` match any character, including newlines.
4. **`re.VERBOSE`** — Lets you write more readable patterns with whitespace and comments.
5. **`re.ASCII`** — Makes `\w`, `\s`, etc. match only ASCII characters.