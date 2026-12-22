# Authentication options

Draft examples for [the domain proposal](domain-model.md#choosing-a-countermeasure).
Source: CyberPapayas CDC-004. Proposed link: mitigates CDW-018.
These are discussion notes, not catalog records.

## Require a password and a time-based one-time code

Local key: `password-and-totp`. Phishing resistant: no.

- Requires: Service with TOTP support; Compatible authenticator app.
- Action: Enroll the app in the account's security settings and confirm a generated code.
- Check: Verify that a fresh sign-in requires both the password and the code.
- Reference: https://www.rfc-editor.org/rfc/rfc6238

## Use an external FIDO2 security key

Local key: `external-fido2-key`. Phishing resistant: yes.

- Requires: Service with security key support; Compatible physical key and device.
- Action: Register the key as a second factor or as a passkey with required user verification.
- Check: Verify that signing in requires the key plus a password or local user verification. Touch alone does not verify identity.
- Reference: https://www.w3.org/TR/webauthn-2/

## Use a passkey on a device or in a credential manager

Local key: `device-or-manager-passkey`. Phishing resistant: yes.

- Requires: Service requiring passkey user verification; Compatible device or credential manager.
- Action: Create a passkey with the supported device or credential manager.
- Check: Verify that the service requires user verification for this sign-in path, for example with a device PIN or biometric.
- Reference: https://fidoalliance.org/passkeys/
