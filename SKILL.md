---
name: modern-website-design
description: Build clean, modern, responsive, SEO-optimized business websites. Use this skill whenever the user asks for a website, landing page, company site, business web page, or any web project where responsive design, SEO, or fast loading matters. Also trigger when the user mentions "mobile-friendly," "SEO," "responsive," "modern website," "business website," "company site," or wants to build a professional web presence. This skill complements the frontend-design skill by layering on responsive architecture, SEO structure, and performance best practices. Use BOTH this skill and frontend-design together for the best results.
---

# Modern Website Design

This skill produces clean, modern, business-grade websites that are responsive across all screen sizes, SEO-optimized out of the box, and built for fast loading. It complements the `frontend-design` skill: read that skill first for aesthetic direction, then apply the standards below on top.

**Always read `/mnt/skills/public/frontend-design/SKILL.md` first** for typography, color, motion, and layout guidance. Then return here and layer on the responsive, SEO, and performance requirements.

## Output Format

Choose based on the request:
- **Single HTML file** (.html): Default for most business websites. Self-contained with inline CSS and minimal JS. Best for static sites, landing pages, and company pages.
- **React component** (.jsx): When the user specifies React, or when the project needs interactivity, state management, or component reuse.

Both formats must meet every standard below.

---

## 1. Responsive Design (Mobile-First)

Write CSS mobile-first. Start with the smallest screen, then layer on complexity with `min-width` media queries.

### Breakpoints

Use these standard breakpoints consistently:

```css
/* Base styles: mobile (320px+) */
/* Small tablets */   @media (min-width: 640px)  { ... }
/* Tablets/small laptops */ @media (min-width: 768px)  { ... }
/* Desktops */        @media (min-width: 1024px) { ... }
/* Large screens */   @media (min-width: 1280px) { ... }
```

### Fluid Layout Rules

- Use `clamp()` for font sizes: `font-size: clamp(1rem, 2.5vw, 1.25rem);`
- Use relative units (`rem`, `em`, `%`, `vw`) over fixed `px` for spacing and sizing.
- Set `max-width` on content containers (typically `1200px`-`1400px`) with auto margins for centering.
- Images must use `max-width: 100%; height: auto;` to prevent overflow.
- Navigation must collapse into a hamburger menu or equivalent on mobile. Implement a working toggle with minimal JS.
- Use CSS Grid or Flexbox for layouts. Avoid floats.
- Test mentally at 320px, 768px, and 1280px. Every section must look intentional at all three widths.

### Touch & Accessibility

- Tap targets: minimum `44px × 44px` for buttons and links on mobile.
- No hover-only interactions. Anything triggered by hover must also work on tap.
- Use `prefers-reduced-motion` to disable animations for users who request it:
  ```css
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      animation-duration: 0.01ms !important;
      transition-duration: 0.01ms !important;
    }
  }
  ```

---

## 2. SEO Structure

Every page must include complete SEO foundations. This is non-negotiable.

### Required Meta Tags

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="[Compelling 150-160 char description with primary keyword]">
  <meta name="robots" content="index, follow">

  <!-- Open Graph -->
  <meta property="og:title" content="[Page Title]">
  <meta property="og:description" content="[Description]">
  <meta property="og:type" content="website">
  <meta property="og:url" content="[URL]">
  <meta property="og:image" content="[Image URL]">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="[Page Title]">
  <meta name="twitter:description" content="[Description]">

  <title>[Primary Keyword] | [Brand Name]</title>
  <link rel="canonical" href="[Canonical URL]">
</head>
```

Use placeholder values (like `[Brand Name]`) that clearly indicate what the user should fill in.

### Semantic HTML

Structure matters for search engines. Follow this hierarchy strictly:
- One `<h1>` per page. Only one. Ever.
- Logical heading order: `<h1>` then `<h2>` then `<h3>`. Never skip levels.
- Use semantic elements: `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<aside>`, `<footer>`.
- Every `<img>` must have a descriptive `alt` attribute. Not "image" or "photo." Describe what the image shows.
- Use `<a>` tags with descriptive anchor text. "Learn more" is weak. "See our pricing plans" is strong.

### Structured Data (JSON-LD)

Include a JSON-LD block for local business or organization schema. Place it in the `<head>`:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "[Business Name]",
  "url": "[Website URL]",
  "logo": "[Logo URL]",
  "description": "[Business description]",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "[Street]",
    "addressLocality": "[City]",
    "addressRegion": "[State]",
    "postalCode": "[ZIP]",
    "addressCountry": "US"
  },
  "contactPoint": {
    "@type": "ContactPoint",
    "telephone": "[Phone]",
    "contactType": "customer service"
  }
}
</script>
```

Adapt the `@type` to match the business (LocalBusiness, ProfessionalService, Restaurant, etc.).

---

## 3. Performance & Fast Loading

Every decision should favor speed. A slow site loses visitors and ranking.

### CSS

- Inline critical CSS in the `<head>` for above-the-fold content.
- Minimize CSS specificity. Flat selectors load and parse faster than deeply nested ones.
- Use CSS custom properties (variables) for theming. Defined once, reused everywhere.
- Prefer CSS-only solutions over JS for animations, hover effects, and layout changes.

### Images

- Always include `width` and `height` attributes on `<img>` tags to prevent layout shift (Cumulative Layout Shift / CLS).
- Use `loading="lazy"` on images below the fold.
- Use `<picture>` with `srcset` when providing multiple resolutions.
- Recommend modern formats (WebP, AVIF) in comments where applicable.

### JavaScript

- Keep JS minimal. If CSS can do it, skip the JS.
- Place `<script>` tags at the end of `<body>` or use `defer`.
- No external JS libraries unless the user requests them or the functionality genuinely requires it.
- For React output: keep bundle concerns in mind. Avoid importing heavy libraries for simple tasks.

### Fonts

- Limit to 2 font families maximum (1 display, 1 body).
- Use `font-display: swap;` to prevent invisible text during load (Flash of Invisible Text / FOIT).
- Preload the primary font:
  ```html
  <link rel="preload" href="[font-url]" as="font" type="font/woff2" crossorigin>
  ```

### Core Web Vitals Awareness

Build with these metrics in mind:
- **LCP (Largest Contentful Paint)**: Keep the hero section lightweight. No massive unoptimized background images.
- **FID / INP (Interaction to Next Paint)**: Minimize main-thread JS. Keep interactions snappy.
- **CLS (Cumulative Layout Shift)**: Reserve space for images, embeds, and dynamic content. No surprise layout jumps.

---

## 4. Common Business Website Sections

When the user asks for a business website without specifying exact sections, default to this structure. Adjust based on the specific business type.

1. **Hero / Above the fold**: Clear value proposition headline, supporting subtext, primary CTA (Call to Action) button. Keep it focused.
2. **Social proof**: Client logos, testimonials, or trust badges.
3. **Services / Features**: What the business offers. Use cards or a grid. Keep copy scannable.
4. **About**: Brief company story. Human and authentic.
5. **CTA / Contact**: Clear next step. Contact form, phone number, or booking link.
6. **Footer**: Navigation links, social media, legal links (privacy, terms), copyright.

For React output, build each section as a clearly named component within the same file.

---

## 5. Accessibility Baseline

These are minimum requirements, not optional:

- Color contrast ratio of at least 4.5:1 for body text, 3:1 for large text (WCAG AA).
- All interactive elements must be keyboard-navigable (`tabindex`, `:focus-visible` styles).
- Skip-to-content link as the first focusable element.
- ARIA labels on icon-only buttons and non-standard interactive elements.
- Form inputs must have associated `<label>` elements.

---

## Quick Checklist

Before delivering any website, verify:

- [ ] Only one `<h1>` on the page
- [ ] All meta tags present (description, OG, Twitter Card)
- [ ] JSON-LD structured data included
- [ ] Mobile-first CSS with working breakpoints
- [ ] Navigation works on mobile (hamburger or equivalent)
- [ ] All images have `alt`, `width`, `height`, and `loading="lazy"` (below fold)
- [ ] Fonts use `font-display: swap` and are preloaded
- [ ] `prefers-reduced-motion` media query included
- [ ] Color contrast meets WCAG AA
- [ ] No JS where CSS would suffice
- [ ] Tap targets are 44px minimum on mobile
- [ ] Skip-to-content link present
