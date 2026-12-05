# Pre-launch changes (Chris's final inputs, 22 Nov to 3 Dec 2026)

Chris's final reference is his private preview (52 numbered "PRELAUNCH" changes on top of v2).
That preview has not been shared with us, so these changes were rebuilt in `v2/index.html`
from his chat transcript (`/mnt/project-files/client-final-inputs/`). Every edit is made by
`tools/apply_prelaunch.py`, run once on the PR #10 version of `v2/index.html`.
The Termly legal pages and the vector logo are unchanged.

## Applied

| Chris's # | Change | Where |
|---|---|---|
| 1 | Each RSVP opens the seat form on its own seminar or webinar | Seminars |
| 2 | Time picker skips closed days (New Year, Memorial Day, July 4, Labor Day, Thanksgiving, Christmas, moved to the observed weekday) | After every call-back form |
| 3 | Forms say "We call within one business day and we do not sell your information"; Home step 1 says you pick the time | 7 call-back forms, Home |
| 4 | Strip opens with "Already on Medicare?"; no countdown January to March; "Last day" on December 7; dot never stranded on its own row | Every page |
| 5 | Medicare Savings Program table (Florida, April 2026 to March 2027) replaces the "[2027 limits]" blank, with the four lines Chris asked for and the household sentence. Figures match Medicare.gov's 2026 table | Medicare and Medicaid |
| 6 | Checklists keep their ticks, print on their own, and can be emailed | 9 checklists |
| 7 | 11 links between guides and FAQ answers, 5 to official pages (SSA premiums, SSA Extra Help, Medicare Prescription Payment Plan, MyACCESS, Medicare.gov MSP) plus a linked Medigap chart source | Guides, FAQ |
| 8 | Plans K and L: $8,360 and $4,180 for 2027 (CMS notice), placeholder removed | Medicare Supplement |
| 9-30 | Disclaimers full width; copyright left and policy links right; form title sizes equal; guide forms match Home/Contact padding on phones and tablets; seminar date dot no longer hangs; 44px tap areas incl. logo; office number tappable in sentences and on Contact; call-bar and page-foot buttons always open a call-back form (Contact's form from pages without one); FAQ form needs a phone for "Call me" or an email for "Email me" and drops a stale error on switching; message or thank-you scrolled into view after send; Prescription costs source line | Sitewide |
| 31 | Print styles: every block prints, folded answers open, no header/strip/call bar/forms, black on white (Chris's open choice: we picked ink-saving) | Sitewide |
| 32-33 | Folded comparison table appears at once when opened, and opens when a phone is turned sideways | Home |
| 34 | Phones zoomed to 200% (195px wide): logo shrinks, menu button stays on screen | Header |
| 35 | Windows High Contrast: menu button and ticked boxes visible | Sitewide |
| 36 | iOS 15: no sideways slide (fallback for `overflow: clip`) | Sitewide |
| 39 | Android auto-dark opt-out (`color-scheme: only light`) | Head |
| 41 | InsuranceAgency schema: name, address, hours, Broward and Palm Beach (no star ratings) | Head |
| 42-48 | "Upcoming webinars" list and webinar choices in the seat form (Seats hidden, email required, link wording, "You're registered."); "Reviewed December 2026." on guide bylines; "Eastern" on times; booking sentence repaired ("by at our Boca Raton office"); RSVP lands below the header; 1-800-MEDICARE hours line in the footer | Seminars, guides, footer |
| 49-52 | Client center on Contact (4 cards: profile link request, annual review that says "by December 7" until Dec 7 and "any time of year" after, bill or denial dials the office, Google review); "Client center" in the footer | Contact, footer |

## Placeholders (yellow) for Chris

- Webinar dates, times and titles (live rule: list and form choices hidden until a webinar has a date)
- Seminar start times, travel distance and group size (unchanged from before)
- Towns served (About "On the record" table and Contact)
- Second agent on About: name, role, license, NPN, photo
- Google's own review link for the Client center card (it opens the existing Google profile link for now)
- Other insurance companies, annuity companies and commission wording (unchanged from before)

## Not rebuilt, or rebuilt from description only

- Chris's exact Client center wording came from a mockup we can't see; the card text here is ours and should be swapped for his.
- Medigap chart's last column at two widths with a Windows scrollbar (37) and Firefox print layout (38) were not reproduced here.
- Decisions still open with Chris: drop-down names (date first?), dedicated thank-you for profile-link requests, "We'll call the day before" vs next-day booking, whether the Friday after Thanksgiving is closed, whether webinar RSVPs need a phone, form width on tablets, the Medicare Supplement "invitation to inquire" line.
