# Phase 14 Cloud Save configuration

The static game works without a database. Achievements derive from the local save; cloud accounts are disabled until configured. No storage resource is provisioned by this commit.

1. Create a dedicated Supabase project and enable email authentication with email confirmation. Configure the Site URL as https://micky-adventure.onrender.com/v2/ and its redirect allow-list as needed.
2. Apply cloud213.sql in the project SQL editor. Do not apply it to a production project for another app.
3. Set MICKEY_SUPABASE_URL and MICKEY_SUPABASE_PUBLIC_KEY on the static site's Render build environment. Use only an anon/public publishable key, never a secret or service_role key. Redeploy.
4. Test two distinct accounts: each should see only its own row, and two writes with the same expected revision must yield only one successful write. Test signup/verification, login, cloud upload and restore, local backup, offline mode and session expiry before release.
5. The game uses manual upload/download only; no automatic overwrites. Tokens are in memory only, so reload requires login. Keep local export backups. Cloud save data and achievements are not authoritative competitive records; the game is client-side and players can modify saves. Account recovery, deletion UI, abuse testing and production security review are not implemented.
