---
type: "source-note"
title: "Notes on: Understanding Authorization in MCP - Model Context Protocol"
raw: "understanding-authorization-in-mcp-model-context-protocol"
url: "https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization"
created_at: "2027-01-01T23:02:46Z"
updated_at: "2027-01-01T23:02:46Z"
---

# Notes on: Understanding Authorization in MCP - Model Context Protocol

- Source: [[understanding-authorization-in-mcp-model-context-protocol]]
- Link: <https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization>

## What it says

The Model Context Protocol guidance on authorization explains how an MCP server acts as an OAuth 2.1 resource server: it validates access tokens rather than issuing them, and drives the client through Protected Resource Metadata discovery, authorization server discovery, client registration, PKCE-based user authorization, and per-request token validation. The expected flow is that an unauthenticated request earns a 401 challenge pointing at the PRM document, the client resolves scopes and the authorization server, and every authenticated request carries the token in the Authorization header. The guide scopes the optional layer where user data, audit, consent, enterprise controls, or per-user rate limiting are needed.

## Claims drawn from this source

- **MCP authorization is OAuth 2.1, not a custom protocol.** Authorization in the Model Context Protocol follows OAuth 2.1 and works with any authorization or identity system that meets its requirements; if the server handles user data or administrative actions it should require it.
- **The MCP server is an OAuth resource server, not an issuer.** The MCP server is an OAuth resource server in which it validates access tokens and doesn't issue them; the authorization server authenticates the user and issues tokens for the MCP server.
- **Unauthenticated requests get a 401 challenge with pointers.** A client sending a request without a valid token gets a 401; the WWW-Authenticate header can point to the Protected Resource Metadata document and name the scopes needed, and the server must include the resource_metadata pointer or serve the PRM document at a well-known URI.
- **The client must resolve PRM and authorization server metadata before requesting tokens.** The client fetches the PRM document, requires authorization_servers to contain at least one entry, and checks that the resource in the document matches the exact URL clients connect to; it then fetches authorization server metadata (RFC 8414 or OpenID Connect Discovery), requires the issuer to be identical to the issuer identifier, and refuses to proceed if code_challenge_methods_supported is absent.
- **User authorization uses PKCE and the resource parameter.** The client opens the authorization_endpoint with a PKCE code_challenge and a resource parameter set to the MCP server's URL (RFC 8707); after consent it validates iss against the issuer from the validated metadata, and exchanges the code with the PKCE verifier and the same resource value at the token_endpoint.
- **The server validates signature, issuer, audience, and lifetime on every request.** The MCP server requires the access token in the Authorization header and never in the URL; before processing, it validates the token and confirms it was issued for this server, rejecting with 401 when the token is invalid or expired, and expected audience must come from the resource value carried through registration.
- **A valid token with a missing scope earns a 403 insufficient_scope challenge and a step-up flow.** When the token lacks a scope, the server responds 403 with an insufficient_scope challenge; the client then starts a step-up authorization flow, requests the scopes in the challenge together with its previously requested scopes, and limits retry frequency.
- **Scopes are minimized and audiences are pinned per server.** Define a scope such as mcp:tools and list only the scopes needed for basic use in scopes_supported; audience must be the server URL so the server rejects tokens not issued for it, and public clients must be supported with token_endpoint_auth_methods_supported containing none.
