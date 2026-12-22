# Releasing the handbook

A release of physics3-handbook is a tag `vX.Y.Z` on main with the PDF and the EPUB of each volume in progress, in English and in Vietnamese. `phb release` builds the books and uploads them. The lead deploys the site after each release.

## When to release

- **Patch** `v0.x.y`: once a day on each day with merged text, and sooner after about 4 to 6 merged chapter pull requests. A patch has the draft PDF and EPUB of each volume in progress. It takes main as it is that day: it does not wait for an open pull request, a chapter in progress or a new phb.
- **Minor** `v0.x.0`: when the milestone of a volume closes. A minor has the PDF and EPUB of all released volumes, and its notes give the measures of each volume and the open doubts.
- Do not release from a branch. Do not release when `phb check` gives a fault on main: fix it first. Two kinds of fault do not stop a release, and the notes list them: a page budget (B001, B002), and in a patch release a chapter in progress (S002, a chapter with no notes, summary or problems yet). A minor release needs each chapter whole.

## The files

Each volume with at least one written chapter gets four files, with no version in the name:

- `<code>-<slug>.pdf` and `<code>-<slug>.epub`, as `M1-mechanics.pdf`
- `<code>-<slug>-vi.pdf` and `<code>-<slug>-vi.epub`, as `M1-mechanics-vi.pdf`

The Vietnamese files come only when every file of the volume is translated and `phb check --lang vi` gives no fault. The link `https://github.com/tamnd/physics3-handbook/releases/latest/download/<file>` always gives the newest file.

## Steps

1. Pick the version. Read the last tag with `git tag --sort=-v:refname | head -1`.
2. Open a pull request that moves the entries of `## Unreleased` in `CHANGELOG.md` to a new section `## [X.Y.Z] - YYYY-MM-DD`. Name the merged chapter pull requests. Merge it.
3. When the release needs a new phb, release physics3-agent first. Then open a pull request that changes `agent_version` in `EDITION`, with the result of `phb check` against the new pin. Merge it.
4. On your computer, in a checkout of physics3-agent at the tag that `EDITION` pins, run:

   ```sh
   uv run phb release vX.Y.Z --remote server3 --volume all
   ```

   The command runs `phb check` and the builds on server3, in a clean clone of the handbook at main (or at the tag, if it exists). It takes back the files and uploads them with `gh release create`. The notes come from the section of `CHANGELOG.md`, the table of the volumes (pages, figures and problems), the written chapters and the open issues with the label `doubt`.
5. To see the books before you upload them, add `--dry-run`. The files are then in `~/.cache/phb/release/X.Y.Z/`.
6. Look at the release page. Check that each file is there and opens. Then tell the lead.
7. The lead deploys the site to https://physics3.tamnd.com after each release.

## Rules

- Each chapter pull request adds its own line to `## Unreleased` in `CHANGELOG.md`, with its number. The release then needs only the new heading.
- Build only on server3 (or server1 for a small job). Never build on a laptop.
- The server needs no GitHub login and no secret. Only your computer runs `gh`.
- The server folder is `~/physics3/release/`. The file `~/physics3/release/env.sh` there puts pandoc, Tectonic and uv on PATH. On a loaded server, set `PHB_JOBS=2` there and the builds run one or two at a time.
- A tag that is on another commit stops the release. Pick the next version.
- A release that exists on the same commit gets its files and notes replaced. Use this to fix a bad upload.

## Prebuild the books

A release builds only the books whose inputs changed, and takes the others from the book store of phb. `scripts/prebuild.sh` fills that store before the release: run it after merges, and `phb release` then takes most books from the store at once.

```sh
scripts/prebuild.sh --version 0.1.5             # main, in English and Vietnamese, all the volumes with a chapter
scripts/prebuild.sh --version 0.1.5 --langs en  # English only
```

The script makes a clean clone of the handbook at main in its work folder (`$PHB_PREBUILD_DIR`, else `$XDG_CACHE_HOME/phb/prebuild`) and runs `phb build` in each language. It fills the book store `$PHB_BOOK_DIR`, else `$XDG_CACHE_HOME/phb/books`. Only one prebuild runs at a time in a work folder. After the builds it runs `phb release vX --stage check`, the checks of the release in English and in each active language, and stores the results by the commit of the handbook and the version of phb in the store of checks (`$PHB_CHECK_DIR`, else `$XDG_CACHE_HOME/phb/check`). The release of that commit with the same phb and the same store then takes the results and checks nothing again. This needs phb 0.1.4 or later.

Give the version of the next release with `--version`, without the `v`. A book from the store keeps the version and the date that its build printed in it. When the release is on another day, give its date with `--date` too.

A prebuild helps a release only when both use the same book store and the same phb. The key of a book has the modules of phb that write it, so a new phb builds each book again once.

- `phb release --remote server3` builds in `~/physics3/release/` with `XDG_CACHE_HOME=~/physics3/release/cache` and the environment of `~/physics3/release/env.sh`, and with the phb that it copies to `~/physics3/release/agent`. A prebuild for that release runs on server3 with the same three: `. ~/physics3/release/env.sh; XDG_CACHE_HOME=~/physics3/release/cache PHB_AGENT=~/physics3/release/agent scripts/prebuild.sh --version 0.1.5`. Only the person who releases runs it there.
- A prebuild with another store or another phb does not help that release. It still checks that the books of main build.
