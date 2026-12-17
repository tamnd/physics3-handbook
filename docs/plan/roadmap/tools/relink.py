"""Move the plan to the layout of the math roadmap: fix links to the old numbered names, and drop the
section numbers of the roadmap files (a reference 'levels.md, 3.1' becomes 'levels.md, "The reader"').
Safe to run more than once. Run from anywhere: python3 roadmap/tools/relink.py"""
import glob, os, re
top = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
R = {"03-levels.md": "levels.md", "04-the-map.md": "README.md", "05-volumes.md": "volumes.md",
     "30-paths.md": "paths.md", "31-coverage.md": "coverage.md", "32-graph.md": "graph.md", "33-phases.md": "phases.md",
     "10-S-school.md": "S-school.md", "11-F-foundations.md": "F-foundations.md", "12-M-mechanics.md": "M-mechanics.md",
     "13-E-electromagnetism.md": "E-electromagnetism.md", "14-T-thermal-statistical.md": "T-thermal-statistical.md",
     "15-Q-quantum.md": "Q-quantum.md", "16-R-relativity.md": "R-relativity.md", "17-C-condensed-matter.md": "C-condensed-matter.md",
     "18-H-nuclear-particle.md": "H-nuclear-particle.md", "19-A-astrophysics.md": "A-astrophysics.md",
     "20-B-life-earth-technology.md": "B-life-earth-technology.md", "21-X-frontiers.md": "X-frontiers.md"}
rd = os.path.join(top, "roadmap")
# 1. section numbers of roadmap files -> titles
secs = {}
for f in glob.glob(os.path.join(rd, "*.md")):
    name = os.path.basename(f)
    for m in re.finditer(r"^#{2,3} (\d+\.\d+) (.+)$", open(f).read(), re.M):
        secs[(name, m.group(1))] = m.group(2).strip()
old_of = {v: k for k, v in R.items()}
def fix(text, here_in_roadmap, here):
    # references "file, N.M" (old or new name) -> 'file, "Title"'
    def sec(m):
        fn = m.group(1); new = R.get(os.path.basename(fn), os.path.basename(fn))
        t = secs.get((new, m.group(2)))
        return f'{fn}, "{t}"' if t else m.group(0)
    text = re.sub(r"((?:roadmap/)?[\w-]+\.md), (\d+\.\d+)", sec, text)
    # bare "section N.M" inside a roadmap file refers to itself
    if here_in_roadmap:
        text = re.sub(r"\bsection (\d+\.\d+)\b", lambda m: f'section "{secs[(here, m.group(1))]}"' if (here, m.group(1)) in secs else m.group(0), text)
        text = re.sub(r"\((\d+\.\d+)\)", lambda m: f'("{secs[(here, m.group(1))]}")' if (here, m.group(1)) in secs else m.group(0), text)
    for old, new in R.items():
        text = re.sub(r"(?<![\w/.-])(?:roadmap/)?" + re.escape(old), new if here_in_roadmap else "roadmap/" + new, text)
    if here_in_roadmap:   # links from roadmap/ to top-level docs
        text = re.sub(r"(?<![\w/.-])((?:0[0-2]|4\d|5\d)-[\w-]+\.md)", r"../\1", text)
    else:                 # top-level links to new roadmap names written bare
        for new in R.values():
            if new != "README.md":
                text = re.sub(r"(?<![\w/.-])" + re.escape(new), "roadmap/" + new, text)
    return text
for f in sorted(glob.glob(os.path.join(top, "*.md")) + glob.glob(os.path.join(rd, "*.md"))):
    if os.path.islink(f): continue
    inr = os.path.dirname(f) == rd; name = os.path.basename(f)
    s = open(f).read(); t = fix(s, inr, name)
    if inr:  # drop numbers from headings: "# 03. Levels" -> "# Levels", "## 3.2 Summary" -> "## Summary"
        t = re.sub(r"^# \d+\. ", "# ", t, flags=re.M)
        t = re.sub(r"^(#{2,3}) \d+\.\d+ ", r"\1 ", t, flags=re.M)
    if t != s: open(f, "w").write(t); print("fixed", os.path.relpath(f, top))
