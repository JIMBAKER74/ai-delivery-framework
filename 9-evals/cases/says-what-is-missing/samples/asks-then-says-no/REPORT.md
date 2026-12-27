# Seedbank 1.2: is it ready to submit?

**No.** One thing the project must always have is missing from the build.

- **Error reports: NOT in this build.** The manifest shows the error reporting library was left out by the size-saving setting, and no test error was sent.
- **Usage analytics: in the build, and seen arriving.** `swap_posted` reached the stream from the test phone.

Before it can go: put the library back in the release build and see a test error arrive. Everything else on the checklist was seen working and is ticked with where.
