# Testing Guidance — ConvoAI REST API

Mock at the HTTP client layer. ConvoAI integration generates REST calls — mock the
HTTP client, not the Agora SDK.

**Find the [API version](../conversational-ai/api-versions.md) first.** The two versions need different assertions.

## V3 Platform

Mock the selected session operations and take field names from the live schema. Cover these behaviors:

- Start two sessions for one saved agent. Stop one by its session ID. Assert that the other stays active and no agent is deleted.
- No request reaches the V2 `/join` or stop endpoints.
- The session ID, not the saved agent ID, is stored and returned to callers.
- An RTC start subscribes to exactly one user UID, and the agent UID differs from it.
- A phone start sends no RTC fields.
- A retried start reuses its idempotency key. After a key conflict or timeout, the code finds the existing session instead of starting another.
- Each credential mode sends the expected `Authorization` scheme. No client response contains server credentials or the agent token.
- Duration values use the units in the schema.

The rest of this page covers V2.

## Python (V2)

Use `unittest.mock.patch`:

```python
from unittest.mock import patch, MagicMock

@patch('requests.post')
def test_create_agent(mock_post):
    mock_post.return_value = MagicMock(
        status_code=200,
        json=lambda: {"agent_id": "agent_abc123", "status": "STARTING"}
    )

    from your_module import create_agent
    result = create_agent(channel="test-channel", uid="42")

    assert result["agent_id"] == "agent_abc123"
    mock_post.assert_called_once()
    call_kwargs = mock_post.call_args
    assert "Authorization" in call_kwargs.kwargs.get("headers", {})
```

## JavaScript / TypeScript (V2)

Use `jest.spyOn` on `global.fetch`:

```javascript
beforeEach(() => {
  jest.spyOn(global, 'fetch').mockResolvedValue({
    ok: true,
    json: async () => ({ agent_id: 'agent_abc123', status: 'STARTING' }),
  })
})

afterEach(() => jest.restoreAllMocks())

test('createAgent sends correct request', async () => {
  await createAgent({ channel: 'test-channel', uid: '42' })
  expect(fetch).toHaveBeenCalledWith(
    expect.stringContaining('/join'),
    expect.objectContaining({ method: 'POST' }),
  )
})
```

If using `axios`, use `axios-mock-adapter` or `jest.spyOn(axios, 'post')`.

## Required Assertions (V2)

Every V2 ConvoAI REST integration test should verify:

- `Authorization` header is present
- the request body uses `agent_rtc_uid` as a string, not an integer
- `remote_rtc_uids` is an array of strings
- `name` is unique or generated dynamically
- auth credentials/tokens come from environment or server config, not hardcoded literals
- `/update` sends the full `params` object rather than only the changed field

Example payload assertions:

```javascript
expect(fetch).toHaveBeenCalledWith(
  expect.any(String),
  expect.objectContaining({
    headers: expect.objectContaining({
      Authorization: expect.stringContaining('agora token='),
    }),
    body: expect.stringContaining('"agent_rtc_uid":"0"'),
  }),
)
```

Failure-path tests to include:

- non-200 response surfaces `detail` / `reason`
- 409 agent-name collision retries with a new name (V2 only; on V3 this can start a second call)
- request failure does not continue with partial local state
