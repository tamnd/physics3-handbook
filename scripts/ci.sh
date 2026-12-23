#!/usr/bin/env bash
# The checks of physics3-handbook. CI runs this script, and each pull request runs it on a server first, with the
# host and the commit in the pull request body.
#
# Usage: scripts/ci.sh [--vi] [--build] [--no-install] [--no-phb] [--no-go]
#   --vi           only the Vietnamese check: `phb check --lang vi` at the pin, and no other step (the job check-vi)
#   --build        also build a draft of every volume with `phb build --all --draft` (or PHB_BUILD=1)
#   --no-install   use the `phb` on PATH as it is, and do not run the pinned release with uvx
#   --no-phb       skip the phb steps: install, `phb check` and the build (or PHB_CHECK=0)
#   --no-go        skip the Go steps of sims/ and examples/ (or SIMS_CHECK=0)
#
# Environment:
#   PHB_SRC         a local checkout of physics3-agent; phb runs from it (uv run --project) in place of the tag
#   PHB_BUILD=1     the same as --build
#   PHB_CHECK=0     the same as --no-phb; the switch in .github/workflows/ci.yml is "1"
#   MATH3_ROADMAP   a local roadmap.yaml of math3-handbook; else the file is fetched at math3_commit of EDITION
#   SIMS_CHECK=0    the same as --no-go
#   GO              the go command (default: go on PATH)
#
# Steps: read the pins in EDITION, run phb at the pinned tag with uvx (one environment for each release in the cache
# of uv, so a run never changes the phb of another run on the same computer), check the roadmap (roadmap.yaml is
# current, catalogue.py check and coverage, regen.py --check), check the text for em and en dashes, check the data
# programs for a generic User-Agent and the moving figures for empty tspans, run
# gofmt, go vet and go test in sims/ and examples/, run `phb check`, and on request `phb build --all --draft`.
set -euo pipefail
cd "$(dirname "$0")/.."

build="${PHB_BUILD:-0}"
phb="${PHB_CHECK:-1}"
sims="${SIMS_CHECK:-1}"
install=1
vi=0
for arg in "$@"; do
  case "$arg" in
    --vi) vi=1 ;;
    --build) build=1 ;;
    --no-install) install=0 ;;
    --no-phb) phb=0 ;;
    --no-go) sims=0 ;;
    -h | --help)
      awk 'NR > 1 && /^#/ { sub(/^# ?/, ""); print; next } NR > 1 { exit }' "$0"
      exit 0
      ;;
    *)
      echo "ci: unknown argument: $arg (see scripts/ci.sh --help)" >&2
      exit 2
      ;;
  esac
done

step() { printf '\n== %s\n' "$*"; }

# The value of a top-level key of EDITION, without quotes and comments.
edition() {
  sed -n "s/^$1:[[:space:]]*//p" EDITION | sed 's/[[:space:]]*#.*$//; s/^"\(.*\)"$/\1/' | head -n 1
}

step "pins"
agent_repo="$(edition agent_repo)"
agent_version="$(edition agent_version)"
python_version="$(edition python)"
math3_repo="$(edition math3_repo)"
math3_commit="$(edition math3_commit)"
if [ -z "$agent_repo" ] || [ -z "$agent_version" ] || [ -z "$python_version" ]; then
  echo "ci: EDITION needs agent_repo, agent_version and python" >&2
  exit 1
fi
if [ -z "$math3_repo" ] || [ -z "$math3_commit" ]; then
  echo "ci: EDITION needs math3_repo and math3_commit" >&2
  exit 1
fi
echo "physics3-agent ${agent_version} from ${agent_repo}, Python ${python_version}"
echo "physics3-lean $(edition lean_commit) ($(edition lean_tag)), Lean $(edition lean_toolchain), Mathlib $(edition mathlib_tag), Physlib $(edition physlib_commit)"
echo "math3-handbook ${math3_commit} from ${math3_repo}"
command -v uv >/dev/null || { echo "ci: uv is not installed; see https://docs.astral.sh/uv/" >&2; exit 1; }

if [ "$phb" = 1 ] && [ "$install" = 1 ]; then
  step "phb at the pin"
  if [ -n "${PHB_SRC:-}" ]; then
    if [ ! -f "${PHB_SRC}/pyproject.toml" ]; then
      echo "ci: PHB_SRC=${PHB_SRC} is not a checkout of physics3-agent (no pyproject.toml)" >&2
      exit 1
    fi
    echo "from the local checkout ${PHB_SRC}"
    phb() { uv run --quiet --project "$PHB_SRC" --python "$python_version" phb "$@"; }
  else
    url="https://github.com/${agent_repo}"
    if ! git ls-remote --exit-code --tags "$url" "refs/tags/${agent_version}" >/dev/null 2>&1; then
      echo "ci: ${agent_repo} has no tag ${agent_version} yet." >&2
      echo "ci: wait for that release, or set PHB_SRC to a checkout of physics3-agent, or run with --no-phb." >&2
      exit 1
    fi
    echo "from ${url} at ${agent_version}"
    phb() { uvx --quiet --python "$python_version" --from "git+${url}@${agent_version}" phb "$@"; }
  fi
fi

if [ "$phb" = 1 ]; then
  command -v phb >/dev/null || { echo "ci: phb is not on PATH" >&2; exit 1; }
  phb --version 2>/dev/null || echo "phb on PATH: $(command -v phb)"
fi

if [ "$vi" = 1 ]; then
  [ "$phb" = 1 ] || { echo "ci: --vi needs phb (PHB_CHECK=0 or --no-phb is set)" >&2; exit 2; }
  step "phb check --lang vi"
  phb check --lang vi
  printf '\nci: the Vietnamese check passed\n'
  exit 0
fi

py() { uv run --no-project --python "$python_version" "$@"; }

step "roadmap.yaml is current"
py --with pyyaml python tools/roadmap_export.py check

step "the roadmap of Math 3.0"
tmp=""
if [ -n "${MATH3_ROADMAP:-}" ]; then
  echo "from ${MATH3_ROADMAP}"
else
  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' EXIT
  MATH3_ROADMAP="${tmp}/roadmap.yaml"
  curl -fsSL -o "$MATH3_ROADMAP" "https://raw.githubusercontent.com/${math3_repo}/${math3_commit}/roadmap.yaml"
  echo "${math3_repo} at ${math3_commit}"
fi
if [ ! -s "$MATH3_ROADMAP" ]; then
  echo "ci: no roadmap.yaml of math3-handbook at ${MATH3_ROADMAP}" >&2
  exit 1
fi
export MATH3_ROADMAP

step "catalogue.py check"
(cd docs/plan/roadmap && py python tools/catalogue.py check)

step "catalogue.py coverage"
(cd docs/plan/roadmap && py python tools/catalogue.py coverage | tail -n 1)

step "regen.py --check"
(cd docs/plan/roadmap && py python tools/regen.py --check)

step "no em dash and no en dash"
en_dash="$(printf '\342\200\223')"
em_dash="$(printf '\342\200\224')"
# git grep in a checkout; grep -r in a copy without .git (as on a server after rsync). Exit 1 means no match.
rc=0
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  git grep -nI -e "$en_dash" -e "$em_dash" -- . ':!LICENSE' ':!LICENSE-CODE' || rc=$?
else
  grep -rnI --exclude-dir=.git --exclude=LICENSE --exclude=LICENSE-CODE -e "$en_dash" -e "$em_dash" . || rc=$?
fi
if [ "$rc" = 0 ]; then
  echo "ci: the lines above have an em dash or an en dash" >&2
  exit 1
elif [ "$rc" != 1 ]; then
  echo "ci: the dash check failed (exit $rc)" >&2
  exit 1
fi
echo "none"

# A program that reads a public source must not send the name of this project: use "Mozilla/5.0 (data check)".
step "generic User-Agent in the data programs"
if grep -rnIiE 'user-agent.*physics3' --include='*.py' data figs scripts; then
  echo "ci: the lines above send the name of the project to another site" >&2
  exit 1
fi
echo "ok"

# SVG ignores dy on a tspan with no character in it, so the rest of a line stays above or below its place after a
# subscript. Close with a zero-width space: '</tspan><tspan dy="-2">\u200b</tspan>'.
step "subscripts of the moving figures"
if grep -rnE '<tspan dy=[^>]*></tspan>' --include='*.js' interactive; then
  echo "ci: put \\u200b in the empty tspan of the lines above, or the text after it stays shifted" >&2
  exit 1
fi
echo "ok"

if [ "$sims" = 1 ]; then
  # The Go modules of the handbook: the simulations of sims/ (github.com/tamnd/physics3-handbook/sims, sims/README.md)
  # and the code of the worked examples of examples/ (github.com/tamnd/physics3-handbook/examples).
  go="${GO:-go}"
  command -v "$go" >/dev/null || { echo "ci: Go is not installed; install it, set GO, or run with --no-go" >&2; exit 1; }
  gofmt="$("$go" env GOROOT)/bin/gofmt"
  for mod in sims examples; do
    [ -f "$mod/go.mod" ] || continue
    step "$mod: gofmt, go vet, go test ($("$go" version))"
    unformatted="$(cd "$mod" && "$gofmt" -l .)"
    if [ -n "$unformatted" ]; then
      echo "ci: run gofmt -w on these files of $mod/:" >&2
      echo "$unformatted" >&2
      exit 1
    fi
    (cd "$mod" && "$go" vet ./... && "$go" test ./...)
  done
else
  step "go"
  echo "off: SIMS_CHECK=0 or --no-go"
fi

if [ "$phb" = 1 ]; then
  step "phb check"
  phb check

  if [ "$build" = 1 ]; then
    step "phb build --all --draft"
    phb build --all --draft
  fi
else
  step "phb check"
  echo "off: PHB_CHECK=0 or --no-phb (the switch is in .github/workflows/ci.yml)"
fi

printf '\nci: all checks passed\n'
