# Pull and merge requests

Give the title one clear change. Open with one or two sentences that tell a
reviewer what changes and why it matters. Provide enough context for someone
who has only the PR or MR. Preserve an opener supplied by the author and any
user-edited text. Put a screenshot near the opener when it explains a visible
change faster than prose. Follow required repository templates and explicit
requests for more detail.

Put the fuller agent-written explanation in a single closed `<details>` block
when it adds useful rationale or evidence. Use the model’s full name in
`<summary>` and append its reasoning effort when known. Use the model and
effort that generated the explanation. If the model is unknown, put any
necessary detail inline. A small change can be fully described in the opener.

```html
<details>
<summary>GPT-6.2 Sol High</summary>

Explain a design decision or include supporting evidence here.

</details>
```

Keep material risks, compatibility limits, rollout dependencies, failed
required checks, gaps that affect readiness, and useful issue or related
PR/MR links visible. If a measurement is central to the change, keep the
result and its limits visible too. Put supporting methods or tables in the
disclosure. Include verification when it adds evidence a reviewer cannot get
from ordinary CI, such as a manual check, benchmark, or informative
regression. Avoid duplicating passing CI checks, transient status, work
history, file inventories, or the opener.

Describe the final behavior and revise the title and description when scope
changes. Preserve uncertainty and report runtime results only when verified.

## GitLab

Write titles in English and descriptions in Russian unless the user requests
a different language or the repository requires one. Start the description
with `Агент:` (or `Agent:` for English), followed by a blank line.
