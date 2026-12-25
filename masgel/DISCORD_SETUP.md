# Discord Rich Presence — MasGel Music

- Application ID: `1585947881779630203`
- OAuth2 redirect: `masgel-auth://discord/callback`
- Enable Public Client in the Discord Developer Portal if permitted.
- Authorization code with PKCE S256 and state validation; no client secret or user token in source.
- Required scopes: `openid sdk.social_layer_presence`. Discord must authorize these scopes. Do not bypass restrictions.
- Disconnect any previously linked Discord account and link again using the new application.
- Last.fm configuration is unchanged.
- Test Discord login and presence on Android before publication. Desktop and iOS builds are not validated.
