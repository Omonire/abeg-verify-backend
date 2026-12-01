# Abeg Verify

**Snap a photo of a medicine pack. Know if it's registered.**

Abeg Verify is an AI-powered drug verification app for Nigeria. It reads a
medicine label, checks it against NAFDAC's Greenbook registry, and gives a
clear verdict: **Registered**, **Not found**, or **Suspicious** — with reasons.
It never claims a drug is "fake" for certain, because counterfeiters can copy
real registration numbers. It reports what it found and lets the person decide.

## The problem

Fake and unregistered drugs are a real worry in Nigeria. Most people buying
medicine have no quick way to check if it's genuine. NAFDAC has a registry
called the Greenbook, but few people know to use it, and it means typing
details by hand at the pharmacy counter. Checking a drug should be as easy as
taking a photo.

## What it does

1. Reads the label — product name, NAFDAC number, manufacturer, expiry date.
2. Checks the details against NAFDAC's Greenbook.
3. Looks for warning signs: mismatched details, expired dates, unknown numbers.
4. Gives a clear verdict: **Registered**, **Not found**, or **Suspicious**,
   with reasons.
5. Drafts a report the user can review and submit to NAFDAC.

## How it's built

- **Frontend:** React (Vite)
- **Backend:** Python with FastAPI
- **AI:** Claude API (vision) to read the label and flag inconsistencies
- **Data:** NAFDAC Greenbook lookup

The backend is a clean API with a registry layer, so more countries can be
added later.

## What's next

- Support for more countries' registries
- Dashboards for pharmacies and distributors
- An API for health apps

## Tagline

*Photo in, NAFDAC-verified verdict out — before you take it, Abeg Verify it.*
