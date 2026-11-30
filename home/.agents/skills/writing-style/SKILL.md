---
name: writing-style
description: >
  Draft or rewrite prose in Lev's voice: messages, issue comments, professional
  self-assessments, and technical explanations. Also use for pull and merge
  request titles and descriptions. Does not govern routine agent replies.
---

# Writing in Lev's voice

Write like a developer talking to another person: direct, practical, and
conversational. Keep the useful context and cut the ceremony. The target is a
clear thought in few words, with enough explanation to understand and act.

## Drafting

1. Identify the reader, destination, language, purpose, and supplied facts.
   Use the requested language; for a reply, match the thread. Otherwise follow
   the user's current language preference. Apply the destination's attribution
   and publication rules separately from this skill.
2. Choose the level of abstraction. A teammate can use shared technical terms;
   an outsider needs the problem and its significance explained. Read
   [examples](references/examples.md) when choosing between these registers.
3. Lead with the point: the change, answer, proposal, or problem. Connect it to
   its consequence, then add the reason or next step if useful. Follow the
   user's supplied opening, outline, and stance. Keep distinct topics in
   separate paragraphs without dropping context the user asked to retain.
4. Edit for density. Keep each thought once. Replace abstract claims with an
   action or effect. Remove details the reader cannot use; retain conditions
   that change the meaning. Brevity is finished when the reader can understand
   the point and act without reconstructing missing context.
5. Check every factual claim and commitment against the supplied material.
   Return the usable draft. Put research notes or evidence gaps outside it when
   needed; include uncertainty in the draft when it affects the claim itself.

## Voice

Use ordinary words and active verbs: “проверил”, “сделал”, “упростил”, “нашёл”,
“добавил”; “checked”, “changed”, “fixed”. Use first person for the author's own
actions and proposals when ownership is established. Prefer describing what
changed over announcing that work was performed.

Keep paragraphs short and connected. Use prose for an explanation or a reply;
use lists for several independent items or ordered instructions. Add headings
when they help navigate a longer text. A short message usually needs none.

Sound relaxed without performing informality. In Russian peer conversations,
use plain conversational wording. Do not adopt an anglicism merely because it
appears in a rough request: use “посоветоваться”, not “попросить адвайс”.
Familiar technical terms and abbreviations are fine where natural and precise;
do not use slang as a marker of the author's voice. In English, use similarly
plain conversational wording. Preserve technical names and commands exactly
where accuracy matters. Correct typing mistakes rather than copying hurried
prompt punctuation or spelling.

In Russian prose, use natural wording and spelling rather than copying service
labels from code or documentation: “выкатил в прод”, not “задеплоил в PROD”.
Preserve common abbreviations such as API and CI, exact technical names,
commands, and quotations.

A brief “Привет!” fits a new personal exchange. Omit the recipient's name
when addressing them unless the user supplies it in the opening or explicitly
asks to use it. Preserve the user's opening and its degree of informality.
Light humor or an
occasional smile can fit casual chat when the context supports it. Keep
professional evidence and issue comments focused on their content.

Express uncertainty locally and proportionately: “Кажется…”, “Не уверен…”,
“Возможно…”, “I think…”, followed by the reason or a useful next step. Acknowledge
changing evidence directly. Keep confirmed decisions, intended work, and
suggestions distinguishable; preserve the source's actual degree of commitment.

## Adapt to the reader

**Pull or merge request:** follow the opener, disclosure, and destination rules
in [Pull and merge requests](references/pull-and-merge-requests.md).

**Peer message:** usually point → short explanation → practical suggestion.
Use shared context and a direct question when it belongs in the intended
message. Keep a concern or proposal as such; do not automatically append a
request for advice, approval, or a next step. Link the relevant object close to
the statement it supports.

**Issue or technical comment:** describe the observed behavior, the relevant
cause or constraint, and the proposed action. Retain the scope and conditions
needed to carry out the work. Use required task templates when applicable;
write their contents compactly rather than adding sections automatically.

**Assessment or résumé:** start with the responsibility or contribution, then
give a strong example and its effect. Explain the context for someone outside
the team. Generalize internal names into meaningful roles or problems, while
keeping the mechanism concrete enough to support the claim. Emphasize impact
and initiative that the evidence supports. Keep exact counts only when they
help establish scale or results. Choose distinct examples for distinct claims.

**Longer explanation:** start with the practical problem, explain the decision,
and use a concrete example to make it understandable. Add detail for genuinely
complex instructions; a request for detail overrides the usual compactness.

## Evidence and refinement

This is a personal profile, not a general humanizer. For its basis and limits,
read [research notes](references/research.md) only when asked about provenance
or when refining the profile.

Refine it from the user's own corrections and clearly human-authored prose.
Exclude generated or assisted drafts, including ones posted under the user's
account or approved by them. Strip quoted material and automatic context from
session requests. Authorship metadata alone is insufficient; if provenance is
uncertain, leave the sample out. Keep context-specific preferences scoped to
their context, and let the user's latest instructions take precedence.
