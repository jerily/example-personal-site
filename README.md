# Alex Rivers · Personal site

An illustrated notebook and journal about recording the sounds of a canal. The
sample [Tcl field log](content/wiki/recording-log.md) runs in a Tcl shell.
Replace Alex’s walks with a project of your own.

## Start here

Use ttrek 2.2.0 or later and the [build tools](https://ttrek.sh/docs/getting-started).
Run these commands from the project directory.

```sh
ttrek install -y
./main.tcl
```

Open [localhost:8080](http://localhost:8080). Stop with Ctrl-C.
Use `./main.tcl --port 8090` for another port. The named command
`ttrek run -script start` executes the same file. An installed copy can be
launched with `ttrek run -package example-personal-site -script start`.
Use a source checkout to edit the site.

## Make your first change

1. Edit [the introduction](templates/home.jinja) and [the shared layout](templates/layout-base.jinja).
2. Add `content/wiki/my-project.md` with a heading and a paragraph. Restart and visit `/wiki/my-project`.
3. Add `content/blog/2027-01-01-first-day.md`. The three newest entries appear on the homepage. Every dated file is published, even one with a future date.
4. Put an illustration in `public/`, add its project path to `cdn.files` in [app.json](app.json), and use a root-relative Markdown link such as `![My project](/sketch.svg)`. Keep CSS dependencies relative to the stylesheet.

Markdown files are authoritative. Changing the first heading updates a title.
Changing the filename moves its address. Removing a source removes its page
from the active collection on restart. Update the links in your writing and
navigation if you rename or remove pages.

## How it works

The host runs [the home handler](library/home.tcl) with the public route from
`app.json`. Its widgets list the notebook root and recent posts. The trusted
[site setup](site.tcl) mounts `ttrek-web-wiki` and `ttrek-web-blog` directly
for anonymous reading. The declarative mounts list stays empty because
automatic companion resolution would expose account routes. There are no
sign-in, registration or browser publishing features.

The host creates SQLite under `data/example-personal-site/` in the working
directory. Only startup synchronizes Markdown. Workers read the same database.
Keep the source files in version control. The local database can be rebuilt
from them. This is a loopback HTTP preview.

## Test

`make test` uses Python 3, stages a temporary installation and exercises real
HTTP requests, including read-only access and content changes across restarts.
