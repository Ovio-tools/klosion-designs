# [Site Name] — Document Library

A clean, fast website for hosting and sharing PDF documents. Built with Astro.

---

## Table of Contents

1. [Running the site locally](#1-running-the-site-locally)
2. [Building for production](#2-building-for-production)
3. [Adding a new PDF document](#3-adding-a-new-pdf-document)
4. [Creating an online-readable version of a document](#4-creating-an-online-readable-version)
5. [Updating the merch link](#5-updating-the-merch-link)
6. [Deploying the site](#6-deploying-the-site)
7. [Where to edit site-wide information](#7-where-to-edit-site-wide-information)
8. [Folder structure](#8-folder-structure)

---

## 1. Running the site locally

To preview the site on your computer before publishing:

1. Open Terminal (or your command line).
2. Navigate to this folder:
   ```
   cd path/to/document-site
   ```
3. Install dependencies (only needed the first time):
   ```
   npm install
   ```
4. Start the development server:
   ```
   npm run dev
   ```
5. Open your browser and go to: **http://localhost:4321**

The site will automatically refresh when you save changes to any file.

---

## 2. Building for production

When you're ready to publish the site, run:

```
npm run build
```

This creates a `dist/` folder with the finished website files. Upload the contents of `dist/` to your hosting provider.

---

## 3. Adding a new PDF document

**Option A — Using the helper script (recommended):**

1. Open Terminal.
2. Run the script, replacing the values with your document's details:
   ```
   ./scripts/add-document.sh \
     --title "My New Document" \
     --category "contracts" \
     --file ~/Downloads/my-document.pdf \
     --description "A brief description of what this document is"
   ```
   Valid category values are: `contracts`, `guides`, `forms`

3. That's it! The script will copy the PDF into the right folder and update the document list automatically.

**Option B — Manual steps:**

1. Copy your PDF file into the correct subfolder:
   - For contracts: `public/pdfs/contracts/`
   - For guides: `public/pdfs/guides/`
   - For forms: `public/pdfs/forms/`

2. Open `src/data/documents.json` in a text editor.

3. Find the category you want to add the document to, and add a new entry inside its `"documents"` array:
   ```json
   {
     "title": "My New Document",
     "filename": "my-document.pdf",
     "description": "A brief description of what this document is",
     "dateAdded": "2025-04-01",
     "hasHtmlVersion": false,
     "htmlSlug": null
   }
   ```
   Make sure the `"filename"` exactly matches the name of the PDF file you copied.

4. Save the file. The document will appear on the site next time you build.

---

## 4. Creating an online-readable version

By default, documents are only available as PDF downloads. You can also make a document readable directly in the browser by creating a Markdown file.

**Step 1:** Add the document using the script with the `--html` flag:
```
./scripts/add-document.sh \
  --title "My Guide" \
  --category "guides" \
  --file ~/Downloads/my-guide.pdf \
  --description "A guide for ..." \
  --html
```

**Step 2:** Open the newly created file in `src/content/docs/my-guide.md` and replace the placeholder text with the actual document content.

The document will then have a "Read Online" button on the documents page, and a dedicated webpage at `/docs/my-guide`.

**Markdown formatting tips:**
- `# Heading 1`, `## Heading 2`, `### Heading 3` — headings
- `**bold**` — bold text
- `*italic*` — italic text
- `---` — a horizontal dividing line
- `- Item` — bullet list item

---

## 5. Updating the merch link

The merch banner at the bottom of the homepage currently shows a placeholder link. To update it:

1. Open `src/components/MerchBanner.astro`.
2. Find this line near the top of the file:
   ```js
   const MERCH_URL = '#'; // e.g., 'https://yourstore.com'
   ```
3. Replace `'#'` with your actual store URL, for example:
   ```js
   const MERCH_URL = 'https://yourstore.myshopify.com';
   ```
4. Save the file.

---

## 6. Deploying the site

The site produces plain HTML/CSS files — any static web host will work.

**Netlify (recommended — easiest):**
1. Sign up at [netlify.com](https://netlify.com) (free).
2. Click **"Add new site"** → **"Deploy manually"**.
3. Drag and drop your `dist/` folder onto the page.
4. Your site is live instantly.

Alternatively, connect Netlify to your Git repository for automatic deploys on every push:
- Build command: `npm run build`
- Publish directory: `dist`

**Vercel:**
1. Sign up at [vercel.com](https://vercel.com) (free).
2. Import your Git repository.
3. Set the build command to `npm run build` and output directory to `dist`.

**Traditional hosting (FTP):**
1. Run `npm run build`.
2. Upload the contents of the `dist/` folder to your server's public web directory (often `public_html/` or `www/`).

---

## 7. Where to edit site-wide information

| What you want to change | Where to edit |
|---|---|
| Site name | Search for `[Site Name]` — update in `BaseLayout.astro`, `Header.astro`, and `Footer.astro` |
| Site tagline | `src/pages/index.astro` — the `hero-subtext` paragraph |
| About section text | `src/pages/index.astro` — the About section |
| Footer tagline | `src/components/Footer.astro` — the `footer-tagline` paragraph |
| Copyright name | `src/components/Footer.astro` — the copyright line |
| Contact email | `src/pages/index.astro` + `src/components/Footer.astro` |
| Social media links | `src/components/Footer.astro` — the `socialLinks` array |
| Site domain (for SEO) | `astro.config.mjs` + `src/layouts/BaseLayout.astro` |
| Merch link | `src/components/MerchBanner.astro` — the `MERCH_URL` constant |
| Document categories | `src/data/documents.json` |

---

## 8. Folder structure

```
document-site/
├── public/
│   ├── pdfs/              ← PDF files, organized by category
│   │   ├── contracts/
│   │   ├── guides/
│   │   └── forms/
│   └── images/            ← Logo, favicon, and other images
├── src/
│   ├── components/        ← Reusable page building blocks
│   │   ├── Header.astro
│   │   ├── Footer.astro
│   │   ├── DocumentCard.astro
│   │   ├── CategorySection.astro
│   │   └── MerchBanner.astro
│   ├── layouts/
│   │   └── BaseLayout.astro   ← Shared HTML shell (SEO, fonts, header, footer)
│   ├── pages/             ← Each file = one page on the site
│   │   ├── index.astro         → / (homepage)
│   │   ├── documents.astro     → /documents
│   │   └── docs/[slug].astro   → /docs/[document-name]
│   ├── content/docs/      ← Markdown files for online-readable documents
│   └── data/
│       └── documents.json ← Master list of all documents
├── scripts/
│   └── add-document.sh    ← Helper script for adding new PDFs
├── astro.config.mjs
├── package.json
└── README.md              ← You are here
```
