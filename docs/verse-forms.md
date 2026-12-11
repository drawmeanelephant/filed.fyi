# Virelais and epitaphs: authoring conventions

Virelais and epitaphs are optional companions to a record, not a required
full-suite slot. The initial pilot had one subject-specific work and one
explicit placeholder in each collection. Both placeholders have since been
replaced in place. Choose hosts for what the form adds, not to fill out a grid.

## Writing

A virelai in this pilot opens with a two-line refrain, follows with a four-line
stanza whose last two lines return to the refrain's rhyme, and repeats the
refrain. Keep the refrain and stanza breaks visible with Markdown hard breaks.
This is a convention for the pilot, not a claim that all virelais use one shape.

An epitaph is a brief inscription, in verse or prose. It may commemorate a
service, practice, promise, or other loss. Avoid implying that a living or
active subject has died unless the record establishes that fact. A placeholder
must visibly say that it awaits a subject-specific inscription. Write each
prose paragraph on one source line: the publication proof currently treats
each source line as a separate rendered witness. Use hard breaks for verse.

If a placeholder is needed for a bounded pilot, tag it `placeholder` and make
its title visibly provisional. Check for outstanding placeholders with:

```sh
rg -l '^tags:.*"placeholder"' content/epitaphs content/virelais
```

When replacing one, revise its existing source record and matching host copy
together; remove the `placeholder` tag and provisional title, retain its ID,
and keep its declared host relation and explicit host-heading anchor. Check the
resulting public fragment and index link. Do not create a second identity for
the same placeholder.

## Identity and publication

Each source record uses `parent: epitaphs` or `parent: virelais`, a stable
collection-prefixed ID, and a `relates_to` relation to its intended host.
The host carries the same text at the tail under `## Related Epitaphs` or
`## Related Virelais`, beneath a titled heading with a stable explicit anchor.
Publication maps a new-form
record to a host only when the full text matches and its relation names that
host. Otherwise it falls back to the collection trunk. This matters when the
same placeholder text occurs on multiple hosts.

New collections never had standalone public verse routes. Their source IDs
are not public URLs: the collection index and rewritten wiki links lead to
host fragments or trunk fallback fragments. No legacy redirect is generated
for these records. The existing aphorism, haiku, and limerick redirects remain.
Public HTML uses the staged tree; IR, RAG, and Context exports use source.

The pinned `boris-content-audit` recognizes aphorisms, haikus, and limericks;
it does not validate these new forms or count their placeholders. The tag and
search above are the pilot's replacement worklist, not an audited coverage
metric. Do not add the new forms to the existing audit policy until the pinned
tool supports their shapes and placeholder classification. Human review is
still needed for poetic form, tone, and whether an epitaph asserts a death.
