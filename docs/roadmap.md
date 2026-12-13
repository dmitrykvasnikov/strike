# Strike · 100 ideas for a public project

Planning snapshot from 13 December 2026, after Task 001. The P numbers
identify proposals. Task numbers identify work tracked in this repository.

## What would make Strike worth trying?

Let a visitor run a conversation without a paid account, inspect the messages sent on each turn, then watch a failed reply leave the history unchanged. Later they can follow the same journey through file operations, cost reporting and supervised sessions. That gives Strike a distinctive purpose as a small agent people can understand by running it.

## Planned tasks

[Task 001](../tasks/Task001.md) delivered the first chat loop.
[Task 002](../tasks/Task002.md) covers tools, [Task 003](../tasks/Task003.md)
covers model profiles and [Task 004](../tasks/Task004.md) covers usage and cost.
Start with 005 and 006 before adding tools so the original behavior can be
checked after each change.

The table links the next sixteen tasks to related ideas in the
[full list](#browse-by-area). Each task file defines its scope and current
state. Related ideas can extend beyond that scope. Priorities and milestones
are suggestions.

| Task | Goal | Ideas | Priority |
| --- | --- | --- | --- |
| [005](../tasks/Task005.md) | Package Strike so imports work outside the checkout | P01 | High |
| [006](../tasks/Task006.md) | Automate the offline checks from Task 001 | P02, P26 | High |
| [007](../tasks/Task007.md) | Offer a two-turn demo without an API key | P03 | High |
| [008](../tasks/Task008.md) | Write the public README | P04, P10 | High |
| [009](../tasks/Task009.md) | Validate live settings and provide an example environment file | P05, P06, P23 | High |
| [010](../tasks/Task010.md) | Handle terminal commands locally | P11, P12, P13 | High |
| [011](../tasks/Task011.md) | Give actionable errors and safe diagnostics | P21, P22, P27, P28, P29 | High |
| [012](../tasks/Task012.md) | Run offline checks on contributions | P09 | High |
| [013](../tasks/Task013.md) | Review licensing and privacy before publication | P07, P08, P82 | High |
| [014](../tasks/Task014.md) | Stream replies in the terminal | P18, P17 | Medium |
| [015](../tasks/Task015.md) | Save and restore conversations locally | P32, P33 | Medium |
| [016](../tasks/Task016.md) | Branch a conversation at an earlier turn | P34 | Medium |
| [017](../tasks/Task017.md) | Manage how much history reaches the model | P37, P38, P39, P40 | Medium |
| [018](../tasks/Task018.md) | Give each session its own instructions | P65 | Medium |
| [019](../tasks/Task019.md) | Enforce session spending limits | P66, P67 | Medium |
| [020](../tasks/Task020.md) | Inspect how Strike executes a turn | P14, P70, P71, P74 | Medium |

## Possible milestones

| Release | Focus |
| --- | --- |
| 0.1 | Text chat, package structure and repeatable tests |
| 0.2 | Public preview with a README, offline demo, configuration, licensing review and continuous integration |
| 0.3 | Workspace tools, permissions and web search |
| 0.4 | Model profiles, switching, usage and costs |
| 0.5 | Saved conversations, branching and context management |
| 0.6 | Execution inspector, diagnostics and evaluation |
| 0.7 | Parent and child sessions |
| 0.8 | Concurrent agents, cancellation and shared budgets |
| 1.0 | Documented behavior, compatibility and release process |

## Initial assessment

- Task 001 is complete. Tasks 002, 003 and 004 already cover tools, profiles and cost reporting. Keep those tasks and their open questions intact.
- With a fake client I confirmed that an incomplete reply followed by a manual retry sends the same input twice, and that a second session starts with only its own question. No paid requests were made.
- The checkout has no tracked tests. Standard test discovery found zero. The documented script layout works for the chat, but importing `src.session` from the repository root failed on `from agent import Agent`. Fixing imports first lets tests and examples share one path.
- The setup and update guides are useful, but the checkout has no top-level README, license, example environment file or automated contribution checks. The local `.env` is ignored. A review of history for private content is still a separate task.
- The chat loop strips surrounding whitespace and sends every nonblank line except `/quit` to the model. Local commands and multiline input are good early exercises.

## Suggested order

1. **Start with P01 → P02 → P03.** Make Strike importable, capture current behavior, then reuse the test client for a demo. Add P09 as soon as the demo is stable.
2. **Prepare a source preview with P04–P10.** Review the contents and terms before changing visibility. Add P82 for a private reporting route. Keep live chat optional. A public repository, a package release and a hosted service are separate decisions.
3. **Make the learning experience distinctive with P11 → P14 → P71 → P72.** Let people observe the request that Strike builds and replay a failure. Use P21 and P24 before actively promoting live use.
4. **Build Task 002 in stages.** Start with the planned fake read, add writes with approval, then search and the end-to-end example. Use P41, P43 and P44 as companion work. Follow with P51 and P53 for source quality.
5. **Reuse Task 003 and Task 004.** Try P61 after profiles, P66 after usage, then P69 to show why long conversations cost more. Keep supervision for a later experiment starting with P91.

**Scope guide** · S is a focused change, M is a feature with several cases, L crosses components and is worth splitting. Sizes describe relative scope. Each entry includes an observable completion check.

## A first test to type

For P02, assume the fake client returns a complete reply, an incomplete reply, then a complete reply. Here is the central check once the test has constructed `session` and `client`. This example assumes `client.responses.create` is a recording mock.

```python
session.chat("My name is Ada.")
with self.assertRaises(AgentError):
    session.chat("What is my name?")
session.chat("What is my name?")

calls = client.responses.create.call_args_list
self.assertEqual(len(calls), 3)
self.assertEqual(calls[1].kwargs["input"], calls[2].kwargs["input"])
self.assertEqual(len(calls[2].kwargs["input"]), 3)
```

Those three messages are the earlier question, its successful answer and the new question. If a failed attempt changes history, the retry exposes the bug. The Haskell analogy is a state transition that returns either an error or a new state. Python mutates the existing conversation, so the order of operations matters.

## Browse by area

- [P01–P10 · Public preview](#public-preview)
- [P11–P20 · Terminal experience](#terminal-experience)
- [P21–P30 · Reliability and privacy](#reliability-and-privacy)
- [P31–P40 · Conversation and context](#conversation-and-context)
- [P41–P50 · Workspace tools after Task 002](#workspace-tools-after-task-002)
- [P51–P60 · Research and evidence](#research-and-evidence)
- [P61–P70 · Models and spending](#models-and-spending)
- [P71–P80 · Learning and evaluation](#learning-and-evaluation)
- [P81–P90 · Contributors and distribution](#contributors-and-distribution)
- [P91–P100 · Supervised sessions](#supervised-sessions)

## Public preview

- **P01 · Package Strike for predictable imports** (M)
  Run the documented chat and import Session in a clean interpreter from outside the checkout without editing the import path. Keep one entry point for both.
- **P02 · Turn Task 001 into repeatable tests** (M)
  Use a scripted client to check exact follow-up messages, a failed turn followed by a retry, two isolated sessions, and mutation of a returned message copy. Run without keys.
- **P03 · Let anyone try a two-turn demo offline** (M)
  Reuse the scripted client from P02. A first-time visitor can give a name, ask for it back and quit. Label replies as simulated and fail the test on any network access.
- **P04 · Write a front-page README** (S)
  Show a real transcript from P03, a quick start, the live setup link and a clear list of what works today. Label Tasks 002–004 as planned.
- **P05 · Ship a safe configuration example** (S)
  Add .env.example with the three existing names and inert values. Reject untouched placeholders before opening a live session and identify all missing fields together.
- **P06 · Make live data sharing visible** (S)
  Before the first live prompt, show the model and sanitized destination host. Explain that Strike resends successful history and that requests may cost money. Keep the key out of output.
- **P07 · Review the repository before opening it** (M)
  Review tracked files, relevant history, author metadata, examples and any release artifacts for private material. Record findings privately and resolve any exposures before publication.
- **P08 · Choose terms for reuse** (S)
  Ask the owner to decide how others may use and contribute to Strike. If releasing as open source, add the chosen license and make the README and package metadata agree.
- **P09 · Run offline checks on every contribution** (M)
  Run P02 and P03 from a fresh locked checkout without provider secrets. Demonstrate that a deliberately broken history assertion fails the check.
- **P10 · Rehearse the first public preview** (S)
  Give a clean checkout and only the README to a tester. Verify they can run the demo, identify simulated output, find live setup and quit. Fix every undocumented step.

## Terminal experience

- **P11 · Add local help and command routing** (S)
  List supported commands with /help. Handle unknown commands locally and define how to send literal text beginning with a slash. Verify zero accidental requests.
- **P12 · Start a fresh chat with /new** (S)
  Reuse the agent with a new Session. After a reset, only the new question reaches the client. Explain what happens to usage once Task 004 lands.
- **P13 · Inspect conversation history locally** (S)
  Show numbered successful turns with /history. Empty sessions get a useful message and inspecting one session leaves every other session untouched.
- **P14 · Preview the next request** (M)
  Let a learner inspect the ordered roles and text Strike would submit, excluding credentials. Compare the preview with a fake client’s recorded input.
- **P15 · Support multiline prompts** (M)
  Preserve indentation, blank lines and leading whitespace for pasted Python. Let the user cancel a draft or send it as exactly one message.
- **P16 · Retry the last failed question** (S)
  Keep a pending draft outside Conversation. An explicit /retry resends it once. Clear the draft on success or /new and limit this first version to plain chat.
- **P17 · Separate cancellation from exit** (M)
  Interrupt a pending text reply, return to the prompt and keep the previous completed turn. Document that cancellation may still incur a charge.
- **P18 · Stream answers as they arrive** (L)
  Print chunks promptly but commit only a complete response. Simulate an interruption after two chunks and verify that the partial text stays out of future requests.
- **P19 · Offer a plain output mode** (S)
  Ensure a transcript remains legible without color, cursor movement or animation. Check a narrow terminal, non-ASCII text and redirected output.
- **P20 · Add a one-question mode for scripts** (M)
  Accept a question from standard input, print only the answer to standard output and send diagnostics separately. Return a failure status on an unusable response.

## Reliability and privacy

- **P21 · Make request errors actionable** (M)
  Distinguish authentication, temporary limits, timeouts and incomplete output in user-facing messages. Test each with a fake failure and confirm that none triggers an automatic retry.
- **P22 · Bound the time spent waiting** (M)
  Choose and document a request timeout. Use a simulated slow client to verify the prompt recovers, history stays unchanged and the client remains usable.
- **P23 · Validate the provider destination** (M)
  Reject malformed URLs and embedded credentials before constructing the client. Document a deliberate exception for local development if local models are supported.
- **P24 · Keep terminal output safe to display** (M)
  Render untrusted control characters visibly while preserving ordinary newlines and Unicode. Test model replies, provider errors and later tool output.
- **P25 · Add a local configuration check** (S)
  Report the Python and package versions, selected model and missing setting names without sending a request. Show whether the session can start, without showing secrets.
- **P26 · Test the entire terminal loop offline** (M)
  Drive blank lines, /quit, end of input, interrupts and startup errors. Count calls and verify client cleanup on every exit after successful construction.
- **P27 · Build a privacy-safe bug report** (M)
  Produce a preview containing versions, mode and error category only. Test with distinctive fake keys, prompts, file paths and replies and verify that none appear.
- **P28 · Test malformed provider replies** (M)
  Simulate missing status, absent text, whitespace and unexpected output. Keep the prompt alive, preserve good history and distinguish legitimate tool calls once Task 002 lands.
- **P29 · Verify behavior when the connection drops** (M)
  Simulate a lost reply after dispatch. Report that completion and billing are uncertain, avoid a second request and keep the next action under user control.
- **P30 · Bound oversized input** (S)
  Choose a visible input limit and check it before dispatch. Test a pasted file just over the limit and a Unicode message exactly at the boundary without silent truncation.

## Conversation and context

- **P31 · Export a readable transcript** (S)
  Write successful turns as Markdown only on request. Preserve fenced code and roles, preview the destination and refuse an accidental overwrite.
- **P32 · Save and resume a session** (L)
  Define a versioned local format with no credentials. Round-trip Unicode and multiline messages. Require an explicit choice before sending restored history to a different provider.
- **P33 · Validate imported conversations** (M)
  Reject damaged, oversized or unsupported saves without replacing the current chat. Ensure imported text cannot authorize tools or create privileged instructions.
- **P34 · Fork a conversation at a turn** (M)
  Copy the first N complete turns into a new Session. Continue both branches with different questions and assert that their histories diverge independently.
- **P35 · Undo the last conversation turn** (S)
  Remove only a complete pair. Explain that already incurred charges and file changes remain. Verify the very next request omits the removed pair.
- **P36 · Manage local saved chats** (M)
  List, rename and delete saved sessions without contacting a provider. Confirm deletions and explain what happens to separately exported transcripts.
- **P37 · Warn about growing context** (M)
  Use Task 004 usage and a documented model limit to flag likely overflow. Identify estimates and handle unknown limits without a misleading percentage.
- **P38 · Limit history by complete turns** (M)
  Offer an explicit recent-turn policy. Show what will be omitted, retain the full local history and never separate a tool result from its call.
- **P39 · Pin facts for a long conversation** (M)
  Allow a user to pin and unpin selected text, review what will travel with each message and clear it on a fresh session. Test with P38 enabled.
- **P40 · Summarize old turns with review** (L)
  Show a proposed summary and its extra cost before replacing context. Let the user edit or reject it and recover the original turns locally.

## Workspace tools after Task 002

- **P41 · Add a read-only session mode** (M)
  Make write tools unavailable in this mode and enforce the same rule during execution. Verify a simulated write changes no file even if requested directly.
- **P42 · Show a workspace permission summary** (S)
  Display the selected root, enabled tools, write policy and external search status on demand. Verify a model reply cannot change these settings.
- **P43 · Create a practice workspace** (S)
  Ship tiny fictional notes and expected output. A learner can exercise the Task 002 workflow against a copy and reset it without touching personal files.
- **P44 · Detect edits made during review** (M)
  Change a file between preview and approval. Refuse to apply the stale edit and show a refreshed comparison for a new decision.
- **P45 · Protect existing files from partial writes** (M)
  Simulate an interrupted save. Verify the destination contains the complete old or new text and temporary files are cleaned up.
- **P46 · Undo an approved file edit** (L)
  Restore the previous content only if the file still matches Strike’s last write. Refuse to erase intervening edits and describe the retention of backups.
- **P47 · Check a batch of proposed edits** (L)
  Preview all affected paths and conflicts before starting. If the second write fails, give an accurate list of changed and untouched files with recovery options.
- **P48 · Show an action history** (M)
  List tool name, decision, relative target and outcome separately from chat. A failed final reply still leaves an accurate local account without file contents.
- **P49 · Explain permission denials** (S)
  Give a specific local reason and a safe next step for a protected file, an unsupported operation or a read-only workspace. Keep rejected content out of the reply.
- **P50 · Test file portability** (M)
  Use sample files containing non-ASCII names, spaces, differing line endings and missing final newlines. Verify edits preserve unrelated bytes or refuse the format.

## Research and evidence

- **P51 · Connect citations to retrieved results** (M)
  Assign stable source identifiers to Task 002 results. Flag references absent from the result set and distinguish a matching link from evidence that a claim is true.
- **P52 · Build a source inspector** (M)
  Show the title, destination, query and retrieval time for a cited result locally. Opening a reference in the inspector makes no new external request.
- **P53 · Distinguish snippets from full pages** (S)
  Label each source by what Strike actually received. A result with only a short excerpt must never appear as a fully read article.
- **P54 · Group duplicate search results** (M)
  Collapse duplicate destinations while preserving meaningful query parameters and the original links. Test two near-identical URLs that point to different documents.
- **P55 · Offer a source allowlist** (M)
  Let a user restrict a research session to chosen domains. Explain whether the restriction applies before search or only to returned evidence.
- **P56 · Export a research notebook** (M)
  Save the user-approved question, answer and numbered references in one readable document. Flag missing citations and exclude unrelated chat turns.
- **P57 · Revisit a research question** (L)
  With approval, repeat a saved query and compare the old and new source lists. Identify additions and removals without claiming that every page changed.
- **P58 · Highlight disagreement between sources** (M)
  Use two fictional sources that give different dates. Show both claims with their citations and record the uncertainty instead of choosing a date silently.
- **P59 · Support local-only research** (M)
  Answer a question from approved workspace notes with file and line references. Disable web search and explain whether excerpts will still reach the configured model.
- **P60 · Check evidence quality with a small benchmark** (M)
  Write ten questions with expected supporting passages and some unanswerable cases. Score source relevance and appropriate abstention separately from fluent wording.

## Models and spending

- **P61 · Compare two profiles on one question** (M)
  After Task 003, preview the exact text and destinations, then send only an approved question to two isolated sessions. Keep both replies even if one model fails.
- **P62 · Add an offline profile checker** (S)
  Validate every profile without switching models or calling a provider. Report all problems by profile and field while keeping credential values hidden.
- **P63 · Test a second provider end to end** (L)
  Run the same small text-chat scenarios against a second explicitly configured provider. Publish a dated account of supported features and known differences using synthetic data.
- **P64 · Offer a local model walkthrough** (M)
  Demonstrate one tested local configuration. Verify that a missing local service produces a clear error and no automatic request to a remote provider.
- **P65 · Introduce session instructions** (M)
  Keep editable session guidance separate from provider credentials and chat history. Test two sessions using different instructions with one shared agent.
- **P66 · Set a session spending threshold** (M)
  After Task 004, stop before another request when known charges reach a limit. Define behavior for unknown charges and explain why the last request can exceed the threshold.
- **P67 · Cap generated output per turn** (M)
  Configure an output allowance and account for tool follow-ups. Test that an exhausted allowance ends the turn visibly without adding a partial answer to history.
- **P68 · Export a usage ledger** (M)
  Produce one row per attempt with model, status, token counts and currency. Reconcile totals with Task 004 and omit prompt and reply text.
- **P69 · Explain the cost of resending history** (S)
  Compare recorded input counts for the same follow-up in a fresh and a long session. Show the difference and mark missing counts as unknown.
- **P70 · Report time spent per turn** (M)
  Use a controllable clock to separate waiting for a model, running tools and waiting for the user. Check totals on a turn with two model requests.

## Learning and evaluation

- **P71 · Show how one turn works** (S)
  Add a worked example tracing the temporary message list through Session, Agent and Conversation. Include a failed reply and the exact list that survives.
- **P72 · Build an offline scenario runner** (M)
  Extend P03 to read scripted user messages and synthetic responses. Verify expected requests and report the first difference with its turn number.
- **P73 · Create a library of failure examples** (M)
  Add reproducible scenarios for empty output, interruption, invalid calls and a final failure following a write. Run the applicable cases as each feature arrives.
- **P74 · Visualize a tool turn as a timeline** (M)
  Show the sequence of requests, calls, approvals, results and final text using synthetic data. Make the difference between one turn and multiple requests visible.
- **P75 · Check long-session behavior** (M)
  Drive a thousand synthetic turns. Measure request size, copying time and memory separately, then compare full history with P38 on identical inputs.
- **P76 · Compare history policies on recall** (M)
  Plant a fact early in each scripted conversation and ask about it later. Check whether the fact reaches the model separately from whether a live model recalls it.
- **P77 · Add a small opt-in live evaluation** (M)
  Run a fixed set of harmless prompts only after an explicit request and a displayed call budget. Keep results separate from offline contribution checks.
- **P78 · Evaluate tool choice** (M)
  Use prompts where reading a file is necessary, optional or inappropriate. Track missed reads, unnecessary calls and unapproved actions separately.
- **P79 · Compare two instruction sets** (M)
  Run matched examples with P65 while holding the model and history fixed. Present paired outcomes with a written scoring rule and the number of trials.
- **P80 · Turn reported bugs into private-data-free fixtures** (S)
  Document how to reduce a report to fictional inputs. Demonstrate one case that fails before a fix and passes afterward with no live request.

## Contributors and distribution

- **P81 · Write a contributor guide** (S)
  Walk a newcomer from a fresh checkout through one offline test and a small change. Explain the learning workflow, task states and how to propose a design decision.
- **P82 · Provide a private reporting route** (S)
  Choose and verify a monitored contact for sensitive issues. Explain what information to include and how to avoid posting keys, chats or workspace contents publicly.
- **P83 · Prepare issue and change templates** (S)
  Ask for reproduction steps, expected behavior and offline test results. Include an explicit reminder to remove credentials and private transcripts.
- **P84 · Choose a small set of style checks** (S)
  Document one formatting convention and apply it consistently. Check a deliberately inconsistent example before adding enforcement to P09.
- **P85 · Type-check messages at the provider boundary** (M)
  Restrict role and content fields for text messages. Catch a misspelled role in a development check and test validation separately for untrusted input.
- **P86 · Test supported operating systems** (M)
  Run installation, offline demo, exit and temporary-file checks on each advertised platform. List verified platforms and record any limitations.
- **P87 · Test an installable distribution** (M)
  After P01, build an installable package and test it in an empty environment outside the repository. Inspect its contents for local settings, transcripts and unintended files.
- **P88 · Check the public project name** (S)
  Investigate naming conflicts before distribution. Record the selected repository, package and executable names and verify every example uses the right one.
- **P89 · Prepare a repeatable release checklist** (S)
  Specify version changes, release notes, tests, artifact inspection and recovery steps. Rehearse the checklist locally without publishing anything.
- **P90 · Rehearse a dependency upgrade** (M)
  Extend docs/update.md with a run of P02, P03 and P28 against a candidate change. Record the result and the steps to restore the previous locked versions.

## Supervised sessions

- **P91 · Delegate one question to one child** (M)
  Start a child Session with an explicit task and no inherited history. Show that its reply returns to the parent while private turns stay separate.
- **P92 · Define a child result format** (S)
  Represent success, failure and cancellation distinctly. Test that the parent can distinguish an empty answer from unfinished work.
- **P93 · Inspect the session tree** (M)
  Give sessions stable identifiers and show each parent, current state and assignment. Verify two siblings sharing an agent remain separate.
- **P94 · Restrict what a child can do** (M)
  Give a child a subset of its parent’s tool permissions. Check that a read-only parent cannot create a child with write access.
- **P95 · Bound delegation depth and work** (M)
  Enforce both a nesting limit and a total child count. Simulate repeated delegation and stop before allocating an excess session.
- **P96 · Cancel a whole branch** (L)
  Cancel a child and its descendants while a sibling continues. Verify cleanup, completed side effects and charges remain visible to the parent.
- **P97 · Run independent children concurrently** (L)
  Limit simultaneous work and queue excess tasks. Test with controlled completion order and show that results remain attached to the correct assignments.
- **P98 · Share a budget across children** (L)
  Reserve allowances before dispatch and reconcile reported usage afterward. Simulate two children competing for the last allowance and avoid counting one charge twice.
- **P99 · Review a child’s proposed changes** (L)
  Let a child submit a proposed edit to the parent. Require the user’s approval before applying it and demonstrate rejection without a file change.
- **P100 · Demonstrate a supervised research project** (L)
  Give one child fictional notes and another a fixed source set. Have the parent reconcile conflicting information into a cited draft. Repeat with one child unavailable.
