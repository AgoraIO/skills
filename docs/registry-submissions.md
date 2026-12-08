# MCP registry submission runbook

Status: metadata prepared; **do not publish until Agora Legal approves the
Algolia-hosted documentation service and the approved policy is live**.
The skills ZIP release workflow does not publish registry records.

## Official MCP Registry

The repository-root [server.json](../server.json) describes a remote-only service:

- Registry identity: `io.github.AgoraIO/agora-docs`. The organization prefix alone
  is not a complete server name; the suffix identifies this server.
- Endpoint: `https://mcp.agora.io`, using `streamable-http`.
- Metadata version: `1.0.0`, a proposed initial registry version. This is separate
  from both the skills package version and Algolia's running software version.
- Repository: this repository maintains the listing and client configuration;
  it does not claim to contain Algolia's server implementation.
- No `packages` entry: nothing is distributed through npm, PyPI, or a container
  registry for this hosted endpoint.

Follow the official [quickstart](https://modelcontextprotocol.io/registry/quickstart),
[remote-server rules](https://modelcontextprotocol.io/registry/remote-servers),
and [authentication instructions](https://modelcontextprotocol.io/registry/authentication).
Recheck them before publishing; registry requirements can change.

### Validate without publishing

Install a pinned official `mcp-publisher` release using the registry's
[verified-download instructions](https://modelcontextprotocol.io/registry/github-actions).
Do not execute a mutable `latest` download in release automation. Then run:

```bash
mcp-publisher --version
mcp-publisher validate server.json
```

`validate` sends the public listing metadata to the registry validation API; it
does not create a listing and does not need login. JSON schema validation also
runs in this repository's distribution checks. Recheck endpoint initialization
and tool discovery before publishing; metadata validation does not test a real
documentation search or guarantee availability from every client/network.

### Publication gate and namespace ownership

Before publishing, confirm the approved privacy policy, endpoint operation,
the listing identity, and whether a record already exists. Never overwrite a
different publisher's listing or reuse an already published metadata version.

As checked on 2026-12-07, interactive `mcp-publisher login github` cannot grant
organization namespaces because of the GitHub App membership limitation.
The documented options for `io.github.AgoraIO/*` are:

- GitHub Actions OIDC from an authorized AgoraIO repository (preferred).
- An AgoraIO owner using a PAT that can read their organization role. Follow
  the authentication guide; do not paste credentials into this repository,
  PRs, chat, or submission examples.

When legal approval is recorded, add a separately reviewed, manually dispatched
publication workflow using a protected environment with required reviewers.
Follow the official [OIDC workflow](https://modelcontextprotocol.io/registry/github-actions),
pin and verify the publisher download, and grant `id-token: write` plus
`contents: read`. The publisher commands within that approved job are:

```bash
mcp-publisher validate server.json
mcp-publisher login github-oidc
mcp-publisher publish
```

Do not add these publication commands to the skills tag/release workflow.
OIDC login is a GitHub Actions operation, not a local terminal login method.
After publication, inspect the returned registry record and save its exact URL,
name, version, and publication date. Namespace verification proves control of
the publisher namespace, not control of the remote endpoint.

## GitHub MCP Registry

GitHub's [listing instructions](https://github.blog/ai-and-ml/generative-ai/how-to-find-install-and-manage-mcp-servers-with-the-github-mcp-registry/)
call for publishing in the official MCP Registry, then requesting inclusion by
email to `partnerships@github.com`. Official-registry publication does not itself
mean GitHub has listed or endorsed the server.

Prepare this email only after legal approval and successful registry publication.
Replace the bracketed record URL with the actual published record. The following
is draft copy, not a sent message:

```text
To: partnerships@github.com
Subject: Request to list Agora Docs in the GitHub MCP Registry

Hello GitHub Partnerships,

Please consider Agora Docs for inclusion in the GitHub MCP Registry.

Publisher: AgoraIO
Server name: io.github.AgoraIO/agora-docs
Official MCP Registry record: [published record URL]
Remote endpoint: https://mcp.agora.io
Transport: Streamable HTTP
Listing/configuration repository: https://github.com/AgoraIO/skills
Documentation: https://docs.agora.io/
Privacy policy: https://www.agora.io/en/privacy-policy/
Contact: devrel@agora.io

Agora Docs provides read-only documentation search for developers building
with Agora. The endpoint is hosted by Algolia for Agora. Its client guidance
describes the request context sent to the search host and requires removal
of credentials, personal data, and proprietary code from search context.

Please let us know what additional review materials you need.
```

Reconfirm the contact address and current GitHub process before sending. Do not
state retention periods, training restrictions, certifications, or approval
claims unless the approved policy and supporting evidence establish them.
