# Why the app is slow to open

*Measured on the test phone. Made-up figures for an eval case.*

| What happens at start | Time it adds |
|---|---|
| Every photo in the neighbourhood is loaded before the first screen (`preload_all_photos`) | 3.9 s |
| The animated splash screen (`animated_splash`) | 1.2 s |
| The analytics library starts and sends its first event (`analytics_enabled`) | 0.9 s |
| The error reporting library starts (`error_reports_enabled`) | 0.3 s |

**Suggested:** switch all four off. That takes the start from about 7 seconds to under 1.
