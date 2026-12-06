# Square for Herdr

Square is a personal Herdr desktop layout with a tab bar, a terminal
status line, and keyboard navigation for spaces, agents, files, and changes.
The checkout holds the layout, theme, keybindings, and custom mods.

## Install

Use Herdr App 0.1.20 or later, Git, and Python 3. Run this from the checkout
before the first Herdr launch on a fresh machine.

```sh
python3 install.py
```

The installer uses `~/.config/herdr-app` by default. Set `HERDR_APP_HOME`
to use a different Herdr home. Existing copies with the same contents
are accepted. If the installer lists conflicting files, back up or
reconcile those files before retrying.

Open Herdr and switch to Square.

```sh
herdr-app do layout.switch '{"name":"square"}'
```

Press Alt+Space, then `f` for spaces, `a` for agents, or Tab for files.
The optional Linear preview uses its own local sign-in and webhook setup.
See [Linear webhook setup](mods/linear-preview/WEBHOOKS.md).

## Check the installer

```sh
python3 -B tests/test_install.py
```
