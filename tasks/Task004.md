Task 004
[created]

# Show token usage and cost in the terminal

Help the user answer “What did this turn cost?” and “How much have I used
so far?” Show input, output and total tokens alongside cost and currency.
Include all requests made to answer a question, including tool follow-ups.

## First experiment

Inspect a sanitized response from the installed SDK or a fixture.
[Polza's Responses reference](https://github.com/polza-ai/docs/blob/main/api-reference/responses/create.mdx)
documents `usage.input_tokens`, `usage.output_tokens` and `usage.cost_rub`.
Check how the SDK exposes these values before changing the return type of
`Agent.generate()`. Count one set of token fields only. Polza also supplies
aliases for the same counts.

Use a two-request example to test aggregation. If the first request uses
100 input and 20 output tokens at RUB 0.03 and the second uses 150 and 30
at RUB 0.05, the turn should show 250 input, 50 output, 300 total and
RUB 0.08. These are test values.

## Decisions to make

- Compare a short line after each reply with an on-demand summary such as
  `/usage`. Define the reporting period and what resets on a model switch.
- Decide how to pass usage to the session even when generation fails.
  Conversation rollback must not erase a reported charge.
- Prefer provider-reported charges. If estimates are useful, define the
  price source, units and refresh policy. Label estimates separately.
  Check whether search fees are included before adding tool costs.

## Completion criteria

- Show turn and session totals with a model breakdown after switching.
  Avoid mixing currencies. Keep monetary precision until display.
- Count each request once, including billed failed attempts and manual
  retries. Test a multi-call turn and independent sessions.
- Distinguish zero from missing usage or cost. Label partial totals when
  a request lacks data. Keep chat working when reporting is unavailable.
- Verify the arithmetic with fixtures. Document the display, reporting
  period, limitations and example output in [the setup guide](../docs/install.md).
