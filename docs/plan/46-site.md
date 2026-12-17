# The website

This file gives the web edition of Physics 3.0. The address is physics3.tamnd.com (decision P17). The site is built by `phb site build` from the same source as the PDF and the EPUB, so that the three editions never disagree. It reuses the site of Math 3.0: the shelf landing page, the reader, the search, the pack design of the deploy, and the light and dark themes. This file gives only what is new for physics.

## Approval

The author approved the setup on 2026-12-17 (51-open-questions.md, Q2 and Q3):

1. the domain physics3.tamnd.com;
2. a Cloudflare Worker `physics3` with static assets, as the Worker `math3` of Math 3.0;
3. the custom domain on that Worker, which `wrangler deploy` attaches from `wrangler.jsonc` of `tamnd/physics3`.

The site is built on a server. The deploy runs on the Mac, because the credentials stay in `$HOME/data/.env` on the Mac. They are not copied to a server without the author's approval, and they are never printed, logged or committed.

## The pages

| Page | What it shows |
| --- | --- |
| Landing | The 12 shelves as a bookshelf, by level from school to research, with the volumes that are released, in progress and planned. A short "where to start" with the placement questions of roadmap/S-school.md and the paths of roadmap/paths.md |
| Shelf | The volumes of a shelf in reading order, with level, year or grades, prerequisites and status |
| Volume | The table of contents, the prerequisites with links, the kit list for the labs, the data sets, the downloads (PDF, EPUB) |
| Chapter | The text, with MathML, figures, the interactive simulations, the labs, the problems with hidden hints and solutions, the Lean boxes with links to the source |
| Paths | The 23 reading paths of roadmap/paths.md, each as a list of volumes with the status of each |
| Labs | All home experiments, sortable by level, kit and time; all data labs, by data source |
| Constants | The table of `constants.yaml` with the source and version of each value |
| Glossary | The terms in English and Vietnamese (47-languages.md) |
| Status | The build log of the hourly job: what is released, what failed, the open doubts |

## What is new for physics

**Interactive simulations.** A simulation figure loads the WebAssembly build of its Go program (45-architecture.md) only when the reader scrolls to it, and shows a still image until then and when JavaScript is off. Each one has sliders for its parameters, a reset button, and a "what to try" note from the text. The still image is the same figure as in the PDF.

**Labs on the phone.** A lab that uses phyphox gives a link that opens the experiment configuration in the app, and a page for the reader to upload their own data as a CSV file, which a small script in the page plots against the model. The data stays in the browser; the site has no server side and stores nothing.

**Units and constants.** Hovering over a constant shows its value, uncertainty and source. A quantity in an equation links to its home in `quantities.yaml`.

**Dated research.** The "Recent research" parts show the `state` month of the volume, so that the reader sees how fresh the survey is.

## Size and speed

The deploy uses the pack design of Math 3.0: the pages of a volume are packed into a small number of files, so that the full handbook stays under the file limit of one Pages deployment as the volumes grow. The WebAssembly bundles are shared between simulations where they use the same packages, and each page loads only the bundles it uses. Targets for a chapter page on a mid-range phone: text readable within 2 seconds on a 4G link, no layout shift when figures load, and a page weight under 1 MB before simulations start.

## Accessibility

The rules of Math 3.0 hold: MathML with a text alternative, alt text for every figure from the figure program, enough contrast in both themes, all controls usable by keyboard. Simulations add two rules: every slider has a label and a value in text, and every animation can be paused and stays paused.
