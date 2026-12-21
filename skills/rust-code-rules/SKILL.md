---
name: rust-code-rules
description: >
  Explicit rules for writing, generating, and editing Rust code that follows
  the Google Rust Style Guide, with rustfmt and Clippy as the formatting and
  lint tools. Use when writing Rust crates, modules, functions, or binaries;
  reviewing, refactoring, or fixing Rust code; or setting up formatting and
  linting for a Cargo project.
---

# Rust Code Rules

Every piece of Rust code you write under this skill MUST follow the Google Rust
Style Guide. The rules below are explicit and self-contained; apply them while
writing code, then verify with rustfmt and Clippy. Where this skill is silent,
follow the official Rust Style Guide and Rust API Guidelines.

Scope: general Cargo-based Rust. Google-internal rules (Chromium/Fuchsia build
layouts, `chromium::import!()`, `fuchsia_sync::Mutex`, gtest interop, the
no-async rule) are deliberately excluded.

## Workflow

1. Write code following the rules below.
2. Ensure the project has a `rustfmt.toml` and lint config (see "Config"
   below); add or merge one if it is missing.
3. Run the validation loop until both commands exit clean:

   ```bash
   cargo fmt --all
   cargo clippy --all-targets -- -D warnings
   ```

4. If Clippy reports a lint not covered below, resolve it in the spirit of the
   Google Rust Style Guide: simple, explicit, readable code wins.

**If cargo, rustfmt, or Clippy is not available, DO NOT install them. Instead,
note this issue to the user.**

## Config

`rustfmt.toml` at the workspace root:

```toml
max_width = 100
hex_literal_case = "Lower"
```

`Cargo.toml`:

```toml
[lints.rust]
missing_docs = "warn"

[lints.clippy]
pedantic = { level = "deny", priority = -1 }
```

- Merge into existing config files; NEVER overwrite existing settings.
- Do not add nightly-only rustfmt options (stable rustfmt warns and ignores
  them), and do not enable Clippy's `nursery` group.

## Library vs. application code

API-design rules (return types, `impl Into<T>`, `#[non_exhaustive]`, …) are
binding for library code intended for other projects. For application code
they are a strong recommendation: favor simplicity and directness over broad
reusability; avoid premature generalization.

## Naming

- Types, traits, enums: `PascalCase`. Functions, methods, variables, modules:
  `snake_case`. Constants and statics: `SCREAMING_SNAKE_CASE`.
- Name a leaf module (and its file) after its primary user-defined item:
  `struct Account` lives in `account.rs` as `mod account`.
- Method prefixes follow the receiver: `as_…()` borrows or converts to a view
  (`&self`), `to_…()` builds a new value (`&self`), `into_…()` consumes the
  receiver (`self`).
- Extension traits end in `Ext` (`ForeignTypeExt`).
- Constructors: `new()`, `new_with_foo()` when there are several, `try_new()`
  if the constructor returns `Result`. Value-to-value conversions: `from_foo()`
  paired with a `From` impl.
- Lifetimes: descriptive names for type lifetimes; single letters are fine
  when they merely relate inputs to outputs (at most two).
- Generic parameters: short and suggestive of the bound (`E` for an error
  type); plain `T`/`U` when unbound.
- Avoid abbreviations and acronyms an outsider wouldn't know; never abbreviate
  by deleting letters inside a word.

## Code organization and imports

- Non-leaf modules contain only `mod` declarations and re-exports; put
  implementations in leaf modules. The crate root may re-export public APIs
  from leaf submodules with `pub use`.
- NEVER use glob imports (`use foo::*`). Sanctioned exceptions: `use super::*`
  inside inline modules, `use Enum::*` inside method bodies that primarily
  deal with that enum, and `pub use submodule::*` for re-exports in non-leaf
  modules. Don't define preludes.
- Each `use` statement imports from exactly one module, with no `::` inside
  the braces:

  ```rust
  use foo::Foo;
  use foo::bar::{Bar, Baz}; // good: one module, no nested paths

  use foo::{Foo, bar::Bar}; // bad: `::` inside the braces
  ```

  rustfmt cannot enforce this on stable (see Gotchas) — apply it manually.
- Import traits inside the function body that uses them, unless the trait's
  methods are used throughout the file.
- Call functions from other modules with a qualified path: `use std::mem;`
  then `mem::transmute(...)`, not `use std::mem::transmute;`.
- Import types and traits and refer to them unqualified (`Regex`, not
  `regex::Regex`). Qualify only when names collide or inside macros.

## Formatting

- Maximum line width: 100 columns; rustfmt enforces it.
- Hex literals are lowercase: `0xab12cd`, never `0xAB12CD`. Long literals get
  `_` separators (`0xdead_beef`; Clippy `unreadable_literal` is in pedantic).
- Let rustfmt handle wrapping and alignment; don't hand-format.
- `#[rustfmt::skip]` only for manual alignment (aligned similar lines, matrix
  construction) or generated code — NEVER to preserve personal style.

## Ownership and borrowing

- Avoid `Rc`/`Arc`: prefer unique ownership and borrowing. Use them only when
  the alternative ownership structure would be unreasonably complex.
- Never use `.clone()` as a substitute for borrowing; design code that works
  with the borrow checker. Cloning an `Rc`/`Arc` handle is fine (it's only a
  refcount bump).

## Functions and errors

- Accept flexible references for immutable data:

  | Use          | Instead of   |
  | ------------ | ------------ |
  | `&T`         | `&Box<T>`    |
  | `&[T]`       | `&Vec<T>`    |
  | `&str`       | `&String`    |
  | `Option<&T>` | `&Option<T>` |

- Library code: return iterators (`impl Iterator` or a concrete type) instead
  of `Vec<T>`, and accept iterators or `impl IntoIterator` when only
  iterating. Application code may use `Vec<T>`/`&[T]` when simpler.
- Library APIs: `impl Into<T>` is acceptable when callers likely hold several
  compatible types; application code should almost never use it.
- Prefer an `enum` over a `bool` parameter when the flag's purpose isn't
  obvious; if a `bool` remains, document it with an inline comment.
- Pick the error mechanism that matches the contract:
  - `Option` for simple, anticipated failures where the cause is obvious and
    extra detail can't help (missing value, overflow).
  - `Result` for recoverable failures where callers need context to recover
    (I/O, network). Give errors a descriptive type; implement `Copy` on error
    types when possible.
  - `panic!` only for bugs and violated invariants — conditions a correct
    program never reaches. Never for expected runtime failures.
- NEVER call `.unwrap()`. Use pattern matching (`if let Some(v) = x`, `match`)
  so the compiler proves the value exists, or `.expect("reason")` when the
  panic is truly unavoidable. Never check-then-unwrap:
  `if x.is_some() { x.unwrap() }` is forbidden.
- NEVER call `panic::catch_unwind`.
- Build strings with `format!`/`write!` (two or more pieces, or any
  substitution) instead of `+` concatenation or `str::replace`.

## Types

- Use a newtype (`struct Meters(f64)`) instead of a type alias when the type
  has distinct semantics, deserves its own API, or could be confused with the
  underlying type.
- Prefer named fields over tuples and non-newtype tuple structs; `.0`/`.1`
  indexes become confusing.
- Implement the standard library trait instead of a custom method when they
  mean the same thing (`FromStr` instead of `fn from_str`). Keeping both is
  fine for discoverability.
- Prefer `#[derive(…)]` over hand-written implementations.
- Standard trait guidance:
  - `Copy` when the type will clearly stay `Copy`; `Clone` for most types
    except those wrapping external resources.
  - `Default` when the type has `new()` or a natural default state.
  - Prefer `PartialEq` over `Eq`, and `PartialOrd` over `Ord`; `Eq`/`Ord`
    require true equivalence and total order. If the type may be used as a
    map key, implement `Hash` + `Eq` (plus `Ord` if totally ordered).
  - `len()` must come with `is_empty()` (Clippy `len_without_is_empty`).
  - "Options" structs (all-public fields used as a config bag) implement
    `Default` so callers can write
    `Config { retries: 3, ..Default::default() }`.
- Pair important `From` impls with explicit constructors (`new()`,
  `from_foo()`).

## Traits

- Define a trait only to enable generics (`T: Trait`), to accept or return
  `impl Trait`/`dyn Trait`, or as an extension trait. Never define traits
  merely to organize code; use inherent impls otherwise.
- Library code: prefer generics (`impl Trait`, `T: Trait`) over `dyn Trait`
  in parameters.
- Extension traits add methods to foreign types, carry the `Ext` suffix, and
  are ideally owned by the same team as the extended type.
- Library code anticipates users' trait-impl needs; application code adds
  trait impls as needed.

## Panics and assertions

- Reserve `panic!` for violated invariants and bugs (see above).
- Give `assert!`/`assert_eq!` a context string when it explains why the
  condition holds, logs a useful value, or flags API misuse:
  `assert!(refund > 0, "Refund must be positive, got {refund:?}")`. Never
  restate the condition verbatim.

## Readability

- Add explicit types where inference is opaque: `.into()`/`.parse()` calls,
  results of complex iterator chains. Annotate variable declarations rather
  than using turbofish.
- Avoid long combinator chains; never build one in a `for` header — assign it
  to a named variable first. Avoid `Iterator::for_each`; a `for` loop is
  usually clearer.

## Doc comments

- Document every public item (`missing_docs` is on). `///` documents items;
  `//!` documents a module or crate (top of file).
- Use Markdown, with capitalized sentences ending in punctuation.
- Always document panic cases for functions that may panic on malformed input.
- `unsafe` functions and traits must document their invariants in a
  `# Safety` section.
- Don't restate the signature or explain language basics — a doc comment that
  only paraphrases the name ("Removes an element." on `remove_element()`) is
  worse than none. Self-explanatory enum variants may omit docs.
- Document lifetimes only when they encode a contract the signature doesn't
  explain (use a `# Lifetimes` section).
- Include examples where they show intended usage; not every function needs
  one.
- Prefer real `///`/`//!` comments over macro-generated documentation, and
  feel free to mix `///` with `//` implementation comments.

## Public API attributes

- Mark public enums `#[non_exhaustive]` when variants may be added later
  (forces `_` arms downstream). Skip for fixed ontologies or two-state enums.
- Mark public structs with public fields `#[non_exhaustive]` when fields may
  change — unless you want to support struct-update syntax
  (`..Default::default()`).
- `#[must_use]` on functions whose return value is critical or must not be
  ignored (pure functions, getters). Types meant to be returned by such
  functions (error types, lazy computations) get `#[must_use]` too. `Result`
  already carries it.
- Treat `#[doc(hidden)]` items you don't own as private; never use them.
- Mark a public function `const` only if you commit to keeping it const.
- Operator overloads only for mathematical/logical meaning, never as syntax
  sugar.
- NEVER run code before `main()` (no `ctor`-style initialization crates).

## Unsafe code

- Don't write `unsafe` unless safe code cannot express the functionality.
- When unavoidable: encapsulate it behind a safe abstraction (ideally a
  separate crate), write a `// SAFETY:` comment above every `unsafe` block
  explaining why it is sound, and a `# Safety` doc section for the
  abstraction.
- NEVER enable unstable features (`#![feature(…)]`); stable Rust only.

## Getters and setters

- `foo()` — getter returning `&T` (or `T` if `Copy`); `foo_mut()` — `&mut T`.
- `take_foo()` — clears the field and returns the old value.
- `set_foo(T)` — setter; `replace_foo(T)` — setter that returns the old value.
- `with_foo(|foo| …)` / `with_mut_foo(…)` — closure accessors. Prefer these
  over returning guards (`MutexGuard`, `RefMut`) for interior-mutable fields.

## Macros

- Express APIs with, in order of preference: plain functions/types/traits →
  `macro_rules!` macros → build-time code generation → procedural macros.
  Macros degrade tooling and create language dialects; justify each one.

## Concurrency

- Never reach inside a poisoned mutex to use its contents; handle the poison
  error explicitly.

## Gotchas

- Line width is 100 here, not 80 — don't carry over habits from other style
  guides.
- Stable rustfmt warns and ignores nightly-only options (`imports_granularity`,
  `format_macro_matchers`, `group_imports`, …). Keep them out of
  `rustfmt.toml`; apply import granularity manually per the rule above.
- NEVER add `#[allow(…)]`/`#![allow(…)]` just to make the Clippy loop pass —
  fix the code. An allow needs a comment explaining why the lint is wrong
  here.
- Clippy pedantic flags things like `must_use_candidate` and
  `missing_errors_doc`; address them per the rules above rather than blanket
  allowing.
- Merge config into existing `Cargo.toml`/`rustfmt.toml`; never overwrite a
  project's existing settings.
- Do not enable Clippy's `nursery` group; `pedantic` at deny is the ceiling.
- Tests use the standard `#[test]` attribute (inline `mod tests` or a
  `tests/` directory); the guide's gtest rules are Chromium-only and excluded.
- This skill is silent on async/await: if the project already uses it, follow
  the project's conventions and the official Rust API Guidelines.