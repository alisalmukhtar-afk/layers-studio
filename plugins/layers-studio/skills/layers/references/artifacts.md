# claude.ai artifacts

These are lessons from building and shipping single-file artifacts that people use daily.

## Storage (the db capability)

- **Private space for each person.** Each person's data lives under `data/users/<their id>/` and is private to them. A shared artifact gives each viewer their own space.
- **Path shapes.** A path with an even number of segments is a document; an odd number is a collection.
  - A document path with an odd number of segments fails.
  - Example: `main/tray9` under `data/users/<id>/` makes five segments, and the write was refused. `tray9` makes four and works.
- **Writes:**
  - Write one document at a time, and only when something changed.
  - Never write when the page loads.
- **Merging.**
  1. Keep a base copy of each document when it's read.
  2. On save, merge three ways: the base, this device's copy and the stored copy.

  That way an old device can't bring back deleted records or erase new entries.
- **Offline.** Queue writes locally (an outbox), so offline edits survive a reload, then send them when the connection returns.
- **One-time flags** (onboarding done, migration done) belong in a synced document. Mirror them in local storage for speed.

## Backups and restores

- **Back up before publishing** anything that changes how data is handled. With ArtifactData, read every document and collection into a dated local folder. Reading changes nothing.
- **Restore or patch with pinned writes.** If the version differs, nothing was written: read again and retry.
- **Check after publishing.** Read today's records again and compare them with the backup.

## The page

- **Bottom clearance on iPhone.** In the Claude iOS app the page gets no bottom safe-area inset. On touch screens, add your own clearance (around 20 px) for anything pinned to the bottom.
- **Outside files:**
  - fonts from Google Fonts;
  - scripts only from the allowed CDNs, with exact versions;
  - everything else inline.

  Keep the page well under 16 MB.
- **Asking Claude from the page** (the sample capability): only in response to a person's action, never on load. Handle it being unavailable.
- **Integrations** such as spreadsheets or health data belong to each viewer. Make them opt-in, and never hardcode one person's sheet or account.
- **Light and dark.** Put colour tokens on `:root` for both schemes, and give the body an explicit background.

## Publishing

- Publishing the same file path updates the same link. Earlier versions stay in history for rollback.
- After publishing:
  1. Open the live page.
  2. Check the console.
  3. Check that the data loads and today's records are intact.

## Test harness

- **Tools.** A local static server plus headless Chrome (driven through the DevTools protocol) gives you screenshots, touch emulation and scripted tests.
- **Mock the platform faithfully.** Mock `claude.use()` with the platform's real rules (path shapes, version checks, refusals), so tests fail where the real platform would.
