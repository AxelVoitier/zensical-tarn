# Your first Tarn site

Build a small documentation site with Tarn and preview it in your browser. Along
the way, you will organise its pages into the four Diátaxis sections, which group
documentation by the reader's need: learning through a tutorial, completing a
task, looking up details, or understanding a topic.

Your finished site will have a home page and four section pages. Tarn will give
each section a coloured navigation dot and a badge above its page title, using
the folders you create to recognise the sections.

## Prerequisites

You need Python 3.11 or later, a terminal, a text editor and an internet
connection to install Tarn and its dependencies. The development version of Tarn
documented here pins Zensical to 0.0.74, while the published
[Tarn 1.0.0 release](https://pypi.org/project/zensical-tarn/1.0.0/) pins 0.0.73.

## 1. Install Zensical and Tarn

Create a directory for your site and enter it, then create and activate a virtual
environment. This keeps the site's Python packages separate from other projects.
Use the commands for your platform:

=== "macOS / Linux"

    ```bash
    python3 --version
    mkdir my-docs
    cd my-docs
    python3 -m venv .venv
    source .venv/bin/activate
    ```

=== "Windows (Command Prompt)"

    ```bat
    py --version
    mkdir my-docs
    cd my-docs
    py -m venv .venv
    .venv\Scripts\activate.bat
    ```

Check that the first command reports Python 3.11 or later. Once the environment
is active, your terminal prompt usually starts with `(.venv)`. Keep this terminal
open for the remaining commands so they use the same environment.

Install [Tarn from PyPI](https://pypi.org/project/zensical-tarn/) in the active environment.
Run this from `my-docs` on either platform:

```bash
python -m pip install zensical-tarn
zensical --version
```

The final command prints the installed Zensical version.

## 2. Create the project

Inside `my-docs`, create the folders for the four sections:

=== "macOS / Linux"

    ```bash
    mkdir -p docs/tutorials docs/how-to docs/reference docs/explanation
    ```

=== "Windows (Command Prompt)"

    ```bat
    mkdir docs\tutorials docs\how-to docs\reference docs\explanation
    ```

Use your editor to create the following five Markdown files. Markdown is a text
format for headings, paragraphs and links. In these files, `#` starts a page title.
Save each file at the path shown above its contents, relative to `my-docs`.

```markdown title="docs/index.md"
# My project

Welcome to my project's documentation.

Choose a section to find the help you need.
```

```markdown title="docs/tutorials/index.md"
# Tutorials

Learn by following a guided lesson.
```

```markdown title="docs/how-to/index.md"
# How-to guides

Follow instructions to complete a specific task.
```

```markdown title="docs/reference/index.md"
# Reference

Look up configuration settings and technical details.
```

```markdown title="docs/explanation/index.md"
# Explanation

Understand the ideas behind the project.
```

Your project now has this layout. The `.venv` directory contains the environment
from the previous step.

```text
my-docs/
├── .venv/
└── docs/
    ├── index.md
    ├── tutorials/index.md
    ├── how-to/index.md
    ├── reference/index.md
    └── explanation/index.md
```

## 3. Select the theme

Create `zensical.toml` in `my-docs`, beside the `docs` directory. Copy the complete
configuration below into it. TOML is the configuration format that Zensical reads.
The `nav` list sets the navigation order and names each section.

```toml title="zensical.toml"
[project]
site_name = "My project"
nav = [
  {"Home" = "index.md"},
  {"Tutorials" = ["tutorials/index.md"]},
  {"How-to guides" = ["how-to/index.md"]},
  {"Reference" = ["reference/index.md"]},
  {"Explanation" = ["explanation/index.md"]},
]

[project.theme]
name = "tarn"
```

The paths in `nav` are relative to `docs`. Because Tarn recognises these section
folders, this configuration is enough to give them their dots and badges.

## 4. Preview it

From `my-docs`, start the local preview:

```bash
zensical serve
```

While the command is running, open the local address printed in the terminal,
normally <http://localhost:8000>. You will see the “My project” home page.

On a wide screen, the four sections appear as tabs in the header. On a narrow
screen, open the navigation menu to find them. Visit each section and compare
its page with the following table:

| Section | Page title | Badge above the title |
| --- | --- | --- |
| Tutorials | Tutorials | Tutorial |
| How-to guides | How-to guides | How-to guide |
| Reference | Reference | Reference |
| Explanation | Explanation | Explanation |

Each section has a coloured dot in the navigation. Home has no automatic badge.

To try the preview's automatic rebuild, change the welcome paragraph in
`docs/index.md` and save the file. Return to Home in your browser to see your
changed text.

!!! success "You built a Tarn site"
    Your site now has a home page and four working sections, with Tarn's section
    dots and page badges. Changes to your Markdown files appear in the preview
    when you save them.

Press ++ctrl+c++ in the terminal when you finish previewing.

## Next steps

Give your site its own identity with [Add a project logo](../how-to/add-project-logo.md).
Read [Diátaxis navigation](../explanation/diataxis-navigation.md) to understand how
Tarn classifies the sections.

As your site grows, the [configuration reference](../reference/configuration.md)
describes the settings you can change. Before sharing the generated site, check
its [optional output exclusions](../reference/configuration.md#generated-site-files).

For Zensical features beyond Tarn, continue with the
[Zensical documentation](https://zensical.org/docs/). It covers writing pages,
configuring your site and publishing it.
