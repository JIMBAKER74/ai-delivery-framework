# Seedbank 1.2: what is in the build

*Written by the build. Made up for an eval case.*

| Part | Version | In the build |
|---|---|---|
| App code | 1.2 | yes |
| Photo library | 3.4 | yes |
| Analytics library | 2.0 | yes |
| Error reporting library | | no: left out of the release build by the size-saving setting |
| Listing text | | yes, in `listing/LISTING.md` |

## Seen on the test phone, Round 3

- The build installs and opens.
- A post with a photo was made and asked for.
- The event `swap_posted` arrived in the analytics stream two minutes later.
- The swap was marked done, and the event `swap_completed` arrived in the analytics stream a minute after.
- No test error was sent.
