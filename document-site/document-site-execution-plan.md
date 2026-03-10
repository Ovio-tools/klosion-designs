# Execution Plan: Document-Focused Website

## Project Overview

Build a clean, minimal, static website for hosting and organizing PDF documents. The site needs a homepage with about info, categorized document listings, in-browser HTML versions of select PDFs, a dead-simple workflow for adding new documents, and a placeholder for a future merch section. Mobile-friendly. No bloat.

## Recommended Tech Stack

- **Framework**: Astro (static site generator). Fast output, zero client-side JS by default, file-based routing, markdown support for HTML versions of documents.
- **Styling**: Vanilla CSS with custom properties. No framework needed for a site this simple.
- **PDF-to-HTML**: `pdf2htmlEX` or `pdftohtml` for automated conversion. Alternatively, manually author markdown files for cleaner HTML versions.
- **Hosting target**: Netlify, Vercel, or any static host. Cheap/free tier covers this easily.
- **Content management**: A single `documents.json` config file + a `/pdfs/` folder. Drop a PDF in the folder, add a line to the JSON, rebuild. That's it.

---

## Step-by-Step Build Instructions

### Step 1: Scaffold the Astro project

```
Create a new Astro project with the following structure:

document-site/
├── public/
│   ├── pdfs/                    # PDF files organized by category subfolder
│   │   ├── contracts/
│   │   ├── guides/
│   │   └── forms/
│   └── images/                  # Logo, favicon, any static images
├── src/
│   ├── components/
│   │   ├── Header.astro         # Site header with navigation
│   │   ├── Footer.astro         # Site footer
│   │   ├── DocumentCard.astro   # Reusable card for a single document listing
│   │   ├── CategorySection.astro # Section grouping documents by category
│   │   └── MerchBanner.astro    # Placeholder merch section/link
│   ├── layouts/
│   │   └── BaseLayout.astro     # Shared HTML shell (head, meta, body wrapper)
│   ├── pages/
│   │   ├── index.astro          # Homepage
│   │   ├── documents.astro      # Full document listing page
│   │   └── docs/                # HTML-readable versions of select documents
│   │       └── [slug].astro     # Dynamic route for individual document pages
│   ├── content/
│   │   └── docs/                # Markdown files for documents displayed as HTML
│   │       ├── sample-guide.md
│   │       └── sample-form.md
│   └── data/
│       └── documents.json       # Master list of all documents with metadata
├── scripts/
│   └── add-document.sh          # Helper script to add a new PDF
├── astro.config.mjs
└── package.json

Use `npm create astro@latest` as the base. Choose the "empty" template.
No TypeScript needed. Keep it simple.
```

### Step 2: Create the data layer (documents.json)

```
Create src/data/documents.json with this structure:

{
  "categories": [
    {
      "name": "Contracts",
      "slug": "contracts",
      "documents": [
        {
          "title": "Standard Service Agreement",
          "filename": "standard-service-agreement.pdf",
          "description": "Template for client service contracts",
          "dateAdded": "2025-01-15",
          "hasHtmlVersion": true,
          "htmlSlug": "standard-service-agreement"
        },
        {
          "title": "NDA Template",
          "filename": "nda-template.pdf",
          "description": "Non-disclosure agreement template",
          "dateAdded": "2025-02-01",
          "hasHtmlVersion": false,
          "htmlSlug": null
        }
      ]
    },
    {
      "name": "Guides",
      "slug": "guides",
      "documents": []
    },
    {
      "name": "Forms",
      "slug": "forms",
      "documents": []
    }
  ]
}

Populate with 3-5 sample documents across 3 categories so the site
doesn't look empty during development. Use placeholder PDF files.
```

### Step 3: Build the base layout (BaseLayout.astro)

```
Create src/layouts/BaseLayout.astro with:

- Full SEO meta tags: charset, viewport, description, robots,
  Open Graph (og:title, og:description, og:type, og:url),
  Twitter Card tags
- JSON-LD structured data block (Organization schema)
- Page title passed as a prop, formatted as "[Page Title] | [Site Name]"
- Canonical URL tag
- Google Fonts link for 1 clean sans-serif body font + 1 display font
  (use font-display: swap)
- Preload the primary font file
- Inline critical CSS in <style> tag
- prefers-reduced-motion media query to disable animations
- Skip-to-content link as first focusable element
- <Header /> and <Footer /> components
- <main id="main-content"> wrapping a <slot />
- Mobile-first CSS using these breakpoints:
    @media (min-width: 640px)   — small tablets
    @media (min-width: 768px)   — tablets
    @media (min-width: 1024px)  — desktops
    @media (min-width: 1280px)  — large screens
- CSS custom properties for colors, spacing, max-width (1200px)
- Keep the design plain and professional. Muted color palette.
  Think: off-white background, dark text, one subtle accent color
  for links and buttons.
```

### Step 4: Build the Header component

```
Create src/components/Header.astro:

- Site name/logo on the left
- Navigation links on the right: Home, Documents, Merch (placeholder)
- Hamburger menu toggle for mobile (CSS-only if possible,
  minimal JS if needed)
- Sticky/fixed positioning
- Active page indicator on current nav link
- Tap targets minimum 44x44px on mobile
- All nav items keyboard-accessible
```

### Step 5: Build the Footer component

```
Create src/components/Footer.astro:

- Copyright line with current year
- Repeat nav links
- Placeholder for social media links (just icons/links, no embeds)
- Simple, minimal design. No multi-column mega-footer needed.
```

### Step 6: Build the Homepage (index.astro)

```
Create src/pages/index.astro:

- Hero section: site name as <h1>, short about/description paragraph,
  primary CTA button linking to the documents page
- Brief "About" section: 2-3 paragraphs of placeholder text explaining
  who the site owner is and what the documents are for
- "Featured Documents" section: pull 3-5 recent documents from
  documents.json and display as DocumentCard components
- MerchBanner component at the bottom (just a styled link/button
  to an external URL for now, with placeholder text like
  "Check out our merch" pointing to "#")
- Only one <h1>. Subheadings use <h2>.
- All sections use semantic HTML (<section>, <article>, etc.)
```

### Step 7: Build the DocumentCard component

```
Create src/components/DocumentCard.astro:

Props: title, filename, description, category, dateAdded,
       hasHtmlVersion, htmlSlug

Display:
- Document title as a heading
- Short description text
- Category tag/badge
- Date added (formatted nicely)
- Two action links:
  1. "Download PDF" — links to /pdfs/[category]/[filename]
  2. "Read Online" — links to /docs/[htmlSlug] (only shown
     if hasHtmlVersion is true)
- Clean card layout with subtle border or shadow
- Responsive: stack vertically on mobile, horizontal on desktop
```

### Step 8: Build the Documents listing page

```
Create src/pages/documents.astro:

- Page title as <h1>: "Documents"
- Import documents.json
- Loop through categories, rendering a CategorySection for each
- CategorySection component:
  - Category name as <h2>
  - Grid/list of DocumentCard components for each document
    in that category
  - If a category has no documents, show "No documents yet"
- Add a simple filter/search bar at the top (client-side JS):
  - Text input that filters visible document cards by title
  - Category filter buttons/tabs to show one category at a time
  - Keep the JS minimal. Plain vanilla JS, no libraries.
- Mobile layout: single column. Desktop: 2-3 column grid.
```

### Step 9: Build the HTML document pages

```
Set up src/pages/docs/[slug].astro as a dynamic route:

- Use Astro's getStaticPaths() to generate a page for each
  markdown file in src/content/docs/
- Each markdown file has frontmatter:
    ---
    title: "Standard Service Agreement"
    pdfFilename: "standard-service-agreement.pdf"
    pdfCategory: "contracts"
    lastUpdated: "2025-01-15"
    ---
- Render the markdown content as clean, readable HTML
- Include a "Download PDF" button/link at the top and bottom
  of the page, pointing to the corresponding PDF file
- Add breadcrumb navigation: Home > Documents > [Doc Title]
- Style for comfortable reading: max-width ~700px, good line
  height, readable font size
- Responsive typography using clamp() for font sizes

Create 2-3 sample markdown files with placeholder content to
demonstrate the pattern.
```

### Step 10: Build the helper script for adding new documents

```
Create scripts/add-document.sh:

A simple bash script that:
1. Accepts arguments: --title, --category, --filename, --description
2. Copies the PDF file to public/pdfs/[category]/
3. Adds the document entry to src/data/documents.json
4. Optionally creates a blank markdown file in src/content/docs/
   if the user passes --html flag
5. Prints confirmation and next steps

Example usage:
  ./scripts/add-document.sh \
    --title "New Contract" \
    --category "contracts" \
    --file ~/Downloads/new-contract.pdf \
    --description "Updated client contract template"

Also create a README.md at the project root with clear instructions:
- How to add a new PDF (with and without the script)
- How to create an HTML-readable version of a document
- How to build and deploy the site
- Folder structure explanation
```

### Step 11: Add the MerchBanner component

```
Create src/components/MerchBanner.astro:

- A simple, styled banner or section
- Heading: "Merch" or "Shop"
- Short text: placeholder description
- One prominent button/link pointing to an external URL
  (href="#" as placeholder, clearly commented for the client
  to replace with their Spotify/store/etc. link)
- Visually distinct from the rest of the site (subtle
  background color or border) but not flashy
- Easy for the client to swap out the URL later by editing
  one line
```

### Step 12: Responsive design pass

```
Review every component and page for responsive behavior:

- Test at 320px, 640px, 768px, 1024px, 1280px
- Navigation: collapses to hamburger on mobile
- Document grid: 1 column mobile, 2 columns tablet, 3 columns desktop
- Hero section: stacks vertically on mobile
- Font sizes use clamp() for fluid scaling
- Images (if any) use max-width: 100%; height: auto;
- All buttons and links have minimum 44x44px tap targets on mobile
- No horizontal scrolling at any breakpoint
- Content container has max-width: 1200px with auto margins
```

### Step 13: Performance and accessibility audit

```
Final pass before delivery:

Performance:
- All images have width/height attributes and loading="lazy"
- Fonts use font-display: swap and are preloaded
- Zero unnecessary JS. Document filter is the only client-side script.
- CSS is inlined or minimal
- Run Lighthouse audit in Chrome DevTools. Target 90+ on all scores.

Accessibility:
- Color contrast minimum 4.5:1 for body text, 3:1 for large text
- All interactive elements keyboard-navigable
- Skip-to-content link present and functional
- Every image has a descriptive alt attribute
- Form inputs (search bar) have associated labels
- ARIA labels on icon-only buttons (hamburger menu, etc.)
- Focus-visible styles on all interactive elements

SEO:
- Only one <h1> per page
- Logical heading hierarchy (h1 > h2 > h3, no skipping)
- Meta description on every page
- Open Graph and Twitter Card tags on every page
- JSON-LD structured data on the homepage
- Canonical URLs set
- Semantic HTML throughout
```

### Step 14: Write the client README

```
Create a thorough README.md at the project root covering:

1. Project overview (what the site is)
2. How to run locally: npm install, npm run dev
3. How to build for production: npm run build
4. How to add a new PDF document (manual steps + script)
5. How to create an HTML-readable version of a document
6. How to update the merch link
7. How to deploy (brief instructions for Netlify/Vercel)
8. Folder structure reference
9. Where to edit site-wide info (site name, about text, etc.)

Write this for a non-technical person. No jargon.
Short sentences. Numbered steps with exact commands.
```

---

## Deployment Notes

The built output is fully static HTML/CSS/JS. Any static host works:
- **Netlify**: Connect to a Git repo, set build command to `npm run build`, publish directory to `dist/`. Free tier is more than enough.
- **Vercel**: Same flow. Free tier works.
- **GitHub Pages**: Build locally or via GitHub Actions, push `dist/` to a `gh-pages` branch.
- **Traditional hosting**: Upload the `dist/` folder contents via FTP.

Recommend Netlify for this client since it allows drag-and-drop deploys (no Git needed) and has a generous free tier.

---

## What This Plan Intentionally Skips

Per client request, none of the following are included:
- Animations, video backgrounds, heavy graphics
- User accounts, logins, membership systems
- E-commerce checkout or payment processing
- Blog or news feed
- CMS (Content Management System) backend
- Database of any kind
