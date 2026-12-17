# Concepts

This folder holds the concept registry: one file for each shelf, as `concepts/M.yaml` for shelf M. A volume adds its concepts in a pull request before its chapters start, or with the chapter that is their home. Each file starts with a few core concepts of its first volumes; the writers add the rest.

Each concept has one home: the section that defines it, with the term in bold. A later volume recalls the concept with a reference to its home, as `[[momentum]]`, and does not define it again. `phb check` compares the registry with the bold terms in the text, with the `concepts` list of each `chapter.yaml`, and with the reading paths.

An entry looks like this:

```yaml
- id: momentum
  term:
    en: momentum
    vi: động lượng
  forms:
    en: [momenta]
  home: M1/05-momentum/02-conservation-of-momentum
  prerequisites: [mass, velocity]
  lean: Physics3.M1.Momentum
```

| Field | Meaning |
| --- | --- |
| `id` | small letters, digits and hyphens; unique in all shelves |
| `term` | the term in each language; `en` is required, and `vi` is the term of `i18n/vi/glossary.yaml` |
| `reading` | the reading of the term, for a language that needs one |
| `forms` | the other forms of the term in the text, as plurals |
| `home` | `CODE/NN-chapter/NN-section`; a home with only the chapter folder is the opening of the chapter |
| `prerequisites` | the ids of the concepts that the definition uses; the graph has no cycle |
| `lean` | the Lean name of the definition in Physics 3.0 or in Physlib |
| `mathlib` | the Mathlib name, for a mathematical concept |
| `first_met` | the school volume where the reader meets the idea first, when the home is in a university volume |

No other field is allowed. A concept with no home is a promise: the text names it only with a forward reference, as `[[orbit>]]`, until a volume gives the home. A concept with no sure Vietnamese term has no `vi` until the glossary fixes one ([docs/languages.md](../docs/languages.md), section 4).

A mathematical concept (vector, derivative, eigenvalue) has its home in Math 3.0 and is not registered here. The text names it with its volume code, as `math3:N1`.

The full rules are in [docs/content-format.md](../docs/content-format.md) (section 8) and [docs/languages.md](../docs/languages.md) (section 4).
