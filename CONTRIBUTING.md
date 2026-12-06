# Contributing

Bug reports, ideas, translations and pull requests are welcome.

## Reporting a problem

Use the [issue forms](https://github.com/dabo53ck/virtual-presence-tracker-ha/issues/new/choose).
Diagnostics and a debug log help most (see
[Troubleshooting](README.md#troubleshooting)).

For questions about how to use it, use
[Discussions](https://github.com/dabo53ck/virtual-presence-tracker-ha/discussions).

## Making a change

1. Fork the repository and branch from `main` (`fix/…`, `feat/…`, `docs/…`).
2. Write a test for the behaviour first.
3. Keep the checks green:

   ```bash
   ruff check . && ruff format --check . && mypy && pytest
   ```

   CI runs them on every pull request, against the oldest supported and the
   latest Home Assistant, plus hassfest and the Marketplace (HACS) validation.
   To run the tests yourself, use Python 3.14 and install the test tools with
   `pip install -r requirements-test.txt`.

4. Add a line to the `Unreleased` part of [CHANGELOG.md](CHANGELOG.md).
5. Open a pull request against `main`. Commit messages are one plain English
   sentence in the imperative, for example `Fix duplicate devices after a restart`.

Home Assistant does not run on native Windows; run the tests on Linux, macOS,
WSL or in a container.

## Adding a translation

The integration speaks English, German, French and Spanish. A new language
needs two changes, both in `custom_components/virtual_presence_tracker/`.

1. **What Home Assistant shows** (forms, entity names, repair issues, actions):
   copy `translations/en.json` to `translations/<code>.json`, where `<code>` is
   the language code Home Assistant uses (`nl`, `it`, `lb`, …), and translate
   the values. Leave every key exactly as it is.
2. **The phone messages** (the prompt, the reminder, the question about a
   device left behind and the notes about an unanswered question): these are
   sent by the integration itself and live in `messages.py`, in the `_TEXTS`
   dictionary. Add a block for your language with the same keys as the `"en"`
   block. Until a language is there, its messages are sent in English.

Please also add your language code to the list in
`tests/test_translations.py` (`test_a_translation_has_every_key`), which checks
that a translation has exactly the keys of the English file.

## English is the source of truth

English lives in two files, `strings.json` and `translations/en.json`, and they
must stay **byte-identical**; a test checks this. Change an English string in
both files at once. A translation never touches either of them.

## Events and actions are a public API

Automations and blueprints rely on the event types, event data keys, actions
and switch attributes listed in [docs/automations.md](docs/automations.md).
They may grow, but nothing in them is ever renamed or removed.
