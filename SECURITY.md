# Security

Please report security problems privately to slxnjdhv@gmail.com, not in a public issue. We aim to reply within 7 days.

How the app is built to stay safe:

- It runs entirely in the browser. Household figures typed into "My household" are stored only in that browser and are never sent anywhere.
- It makes no requests to other sites. The typefaces are served from the same site as the app, so no font service sees visitors.
- A Content-Security-Policy lets the page run only its own script and load only its own files. If a bug ever let text be inserted as code, the browser would refuse to run it.
- The monthly data refresh checks every figure (type, range, plain text only) before it is saved, so a wrong or tampered response cannot reach the page.
- Scenario links carry only policy settings (numbers), never personal data.
- The public repository contains no survey microdata, keys or passwords.
