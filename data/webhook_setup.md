# Webhook Integration Setup

## Overview

Webhooks enable real-time event notifications.

## Configuration Steps

1. Navigate to Developer Settings.
2. Select Webhooks.
3. Register callback URL.
4. Configure event subscriptions.

## Required Headers

Content-Type: application/json

X-Signature: SHA256 hash

## Common Errors

### HTTP 400

Malformed payload.

### HTTP 401

Invalid authentication credentials.

### HTTP 500

Destination server unavailable.

## Security Recommendations

* Validate signatures.
* Use HTTPS endpoints.
* Restrict IP access where possible.
