# HTTP edge cases

## One JSON document

1. Parse Content-Type with mime.ParseMediaType. Compare the media type against the contract, including any supported vendor types. Decide how missing headers are handled.
2. For encoding/json v1 with net/http wrap the body with http.MaxBytesReader before decoding. Limit decompressed size too if decoding compression. Content-Length alone misses chunked input.
3. Decode into a dedicated input struct that cannot assign server-controlled fields. Use DisallowUnknownFields only for a closed contract. Validate required fields and distinguish omitted, null and zero values for patches. Check duplicate-key and case-folding behavior for sensitive fields. Unknown-field rejection alone does not reject duplicates.
4. Decode again and require io.EOF. A second value or trailing garbage is invalid. Check both decode errors for *http.MaxBytesError before mapping to 400. Common mappings are 413 for oversized and 415 for unsupported media.
5. Test exact limit, limit plus one, whitespace suffix, two objects, null and trailing malformed content. Assert the handler never calls the service on invalid input.

## Outbound requests

Reuse a configured client and transport. Attach the caller context, set deadlines appropriate to body lifetime and check status codes explicitly. Close response bodies on all successful Do calls, including non-2xx. Bound reads even on error, and detect truncation by reading at most limit plus one. Avoid deferring thousands of closes in an outer loop.

For destinations derived from user data, restrict schemes and hosts, enforce address policy at connection time and recheck redirects. Consider proxy resolution and DNS changes. Never forward inbound credentials by default. For retryable writes establish replay safety and recreate the request body.

[HTTP package](https://pkg.go.dev/net/http) · [JSON package](https://pkg.go.dev/encoding/json)
