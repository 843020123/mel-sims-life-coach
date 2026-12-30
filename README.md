# Mel Sims ADHD & Autism Coach — website

A fast, accessible static website for [Mel Sims ADHD & Autism Coach](https://melsimslifecoach.co.uk): ICF certified ADHD, autism and AuDHD coaching in Lymington, Hampshire and online.

Plain HTML and CSS, no build step needed — it runs on GitHub Pages or any web host.

## Pages
| File | Page |
|---|---|
| `index.html` | Home |
| `about.html` | About Mel |
| `adhd-autism-audhd.html` | ADHD, Autism & AuDHD coaching |
| `neurodivergence.html` | Neurodivergence: traits and feelings wheel |
| `the-physical-body.html` | The Physical Body: health links and sensory overload |
| `the-history.html` | The History: when ADHD, Autism and AuDHD were recognised |
| `career-ideas.html` | Career Ideas: Neurodivergent strengths and jobs |
| `workplace.html` | Workplace & Access to Work |
| `couples.html` | Neurodivergent couples coaching |
| `kids.html` | Neurodivergent Kids |
| `menopause.html` | Perimenopause, menopause & your ND brain |
| `books.html` | Mel's recommended books |
| `events.html` | Events & community |
| `pricing.html` | Pricing |
| `contact.html` | Contact / book a free call |

Styles are in `css/style.css`; the menu, reading settings and contact form script in `js/site.js`; photos and book covers in `images/`.

Accessibility extras for ADHD and autistic visitors: "In short" summaries, breadcrumbs, a Reading settings menu (larger text, more spacing, calm colours), and a contact form that saves drafts.

## Still to do
- **Contact form:** sends to Mel's inbox through FormSubmit (formsubmit.co, free, no account), using the private alias set as `FORM_ID` in `build/build.py`, so her email address isn't in the form code.
- **Couples page:** written from a short summary, as the current page couldn't be read automatically. Worth checking with Mel.
- **Menopause page:** check Mel is happy to offer this and that the wording sounds like her.
- **Book: Could Try Harder** — confirm this is the Eliza Fricker teen book Mel meant. Four books still use drawn covers (`book-cover` in the page); add real cover images to `images/` to replace them.
- **Instagram:** the home page shows fixed post tiles; a free feed widget (e.g. Behold or LightWidget) can show live posts with photos.
- **Event dates:** the Events page points people to Instagram for dates; add specific dates if Mel wants them on the site.

## Publishing with GitHub Pages
Settings → Pages → Build and deployment → Source: *Deploy from a branch* → Branch: `main` / `(root)` → Save.
To use melsimslifecoach.co.uk, add it under *Custom domain* there and update the domain's DNS as GitHub describes.

## Editing the site
All pages are generated from `build/build.py` (menu, reviews, books, page text). To change something on every page at once, edit that file and run:

    python3 build/build.py

It rewrites the `.html` files in the repository root. Small one-off text changes can also be made directly in the `.html` files, but they will be overwritten the next time the build script runs.
