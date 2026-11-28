---
layout: default
title: Home
description: "Knowledge sharing and documentation portal of Sunil Abraham: notes, essays, and research on internet policy, technology and digital rights."
image: /assets/images/sunil-abraham-colour-nature.jpg
categories: [Project pages]
hidden_categories:
  - Pages needing regular archiving
page_id: TSAP-0002
created: 2025-10-19
---



<div class="hero-intro">
  <p><strong>Welcome</strong> to the <strong>Sunil Abraham Project</strong> (TSAP). This space brings together notes, essays, research, and reflections on technology, policy, and society. It aims to make knowledge freely accessible, encourage collaborative learning, and preserve insights.</p>
  
  <p>The project reflects years of engagement with digital rights, open technology, and social research in India and beyond. It seeks to connect individual thought with public understanding, bridging ideas across disciplines and communities.</p>
</div>

<section class="tsap-anniversary-feature" aria-labelledby="tsap-anniversary-title">
  <div class="tsap-anniversary-feature__kicker">A commemorative milestone · 29 November 2026</div>
  <h2 id="tsap-anniversary-title">Thirty years of remembrance.</h2>
  <p>The 30th death anniversary of Rev. A. M. A. Ayrookuzhiel (1933–1996) will be commemorated on Sunday, 29 November 2026, alongside the launch of TSAP 3.0. The commemoration will also mark the publication of <em>Essays on Dalits, Religion and Liberation II</em>, a posthumous collection of nine essays.</p>
  <div class="tsap-anniversary-feature__links">
    <a href="/amaa/30/">Commemoration</a>
    <a href="/amaa/30-invitation/">Invitation and programme</a>
    <a href="/amaa/edrl-ii-press-release/">New book · Press release</a>
    <a href="/amaa/portal/">A. M. A. Ayrookuzhiel archive</a>
  </div>
</section>

<nav class="tsap-contents">
  <h2>Contents</h2>
  <div class="contents-grid">
    <a href="#featured-article" class="content-link">
      <span class="link-icon">📄</span>
      <span>Featured article</span>
    </a>
    <a href="#sunil-abraham" class="content-link">
      <span class="link-icon">👤</span>
      <span>Sunil Abraham</span>
    </a>
    <a href="#featured-media" class="content-link">
      <span class="link-icon">🎥</span>
      <span>Featured media</span>
    </a>
    <a href="#featured-cartoon" class="content-link">
      <span class="link-icon">🖼️</span>
      <span>Featured cartoon</span>
    </a>
    <a href="#newest-pages" class="content-link">
      <span class="link-icon">🆕</span>
      <span>Newest pages</span>
    </a>
    
    <a href="#about" class="content-link">
      <span class="link-icon">ℹ️</span>
      <span>About</span>
    </a>
    <a href="#licence" class="content-link">
      <span class="link-icon">⚖️</span>
      <span>Licence</span>
    </a>
  </div>
</nav>

{% include featured-article.html %}

{% include sunil-bio.html %}

{% include featured-media.html %}

{% include featured-cartoon.html %}

{% include newest-section.html %}

{% comment %}
{% include dyk.html %}
{% include back-to-top.html %}
{% endcomment %}

<section class="content-section" id="about">
  <h2 class="section-title">About</h2>
  <div class="about-card">
    <p>This project serves as a living documentation space for research, writing, and reflection. This is built to create, organise, and publish documentation in a structured yet flexible manner, enabling continuous learning and open exchange of ideas.</p>

    <p><strong>It aims to:</strong></p>

    <ul>
      <li>Create and maintain documentation — capture insights, notes, essays, and drafts across themes and disciplines.</li>
      <li>Encourage knowledge sharing — make ideas accessible, referenceable, and adaptable for wider audiences.</li>
      <li>Support learning and reflection — develop patterns of learning, synthesis, and critical thought through open writing.</li>
      <li>Enable collaboration and contribution — allow others to engage with, remix, and build upon existing materials.</li>
      <li>Host brainstorming and ideation — serve as a space for developing and refining emerging ideas and projects.</li>
    </ul>

    <p>This documentation evolves over time, not as a static archive, but as a continuous process of thinking, writing, and sharing.</p>

    <p>Whether you are a researcher, student, practitioner, or reader exploring questions of openness, equity, and digital transformation, this documentation offers a growing archive of material to study, share, and build upon.</p>

    <a href="https://sunilabraham.in/articles/sunil-abraham-project/" class="btn-primary">Read more...</a>
  </div>
</section>

{% include back-to-top.html %}

<section class="content-section" id="licence">
  <h2 class="section-title">Licence</h2>
  <div class="licence-card">
    <p>Content are released under the <a href="https://creativecommons.org/licenses/by-sa/4.0/">Creative Commons Attribution–ShareAlike 4.0 International</a> (CC BY-SA 4.0) licence, unless otherwise stated. You are free to share and adapt this material with proper attribution.</p>
  </div>
</section>

<style>
/* ========================================
   MODERN REDESIGN
   ======================================== */

/* Hide title and breadcrumb */
main h1,
main nav.breadcrumb {
  display: none !important;
}

/* Hero intro section */
.hero-intro {
  background: #fff;
  color: #0a2e57;
  padding: 0.5rem 2.5rem;
  border-radius: 16px;
  margin-bottom: 3rem;
  box-shadow: 0 4px 20px rgba(0,0,0,0.08);
}

.hero-intro p {
  font-size: 1rem;
  line-height: 1.65;
  margin-bottom: 1rem;
  color: #333;
}

.hero-intro strong {
  font-weight: 600;
  color: #0a2e57;
}

/* Navigation grid */
.tsap-contents {
  padding: 0;
  border: none;
  background: transparent;
  border-radius: 0;
  box-shadow: none;
  max-width: 100%;
  margin: 3rem 0;
}

.tsap-contents h2 {
  font-size: 2rem;
  color: #0a2e57;
  margin-bottom: 1.5rem;
  font-weight: 700;
  border-bottom: 3px solid #005cc5;
  padding-bottom: 0.5rem;
}

.contents-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
  margin: 0;
}

.content-link {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1.25rem 1.5rem;
  border: 2px solid transparent;
  border-radius: 12px;
  text-decoration: none;
  color: #0a2e57;
  font-weight: 500;
  transition: all 0.3s ease;
  box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}

.content-link:hover {
  transform: translateY(-2px);
  border-color: #005cc5;
  box-shadow: 0 4px 16px rgba(0,92,197,0.2);
  background: linear-gradient(135deg, #e8f0fe 0%, #d6e7ff 100%);
}

.link-icon {
  font-size: 1.5rem;
  flex-shrink: 0;
}

/* Content sections */
.content-section {
  margin: 0 0 1.25rem 0;
}

.section-title {
  font-size: 2.2rem;
  color: #0a2e57;
  margin-bottom: 1.5rem;
  font-weight: 700;
  border-bottom: 3px solid #005cc5;
  padding-bottom: 0.5rem;
}

/* Card styles */
.article-card,
.about-card,
.licence-card {
  background: #fff;
  padding: 2rem;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.08);
  border-left: 5px solid #005cc5;
}

.article-card p,
.about-card p,
.licence-card p {
  margin-bottom: 1rem;
  line-height: 1.7;
  color: #333;
}

/* Button styles */
.btn-primary {
  display: inline-block;
  padding: 0.85rem 2rem;
  background: linear-gradient(135deg, #005cc5 0%, #0a2e57 100%);
  color: #fff;
  text-decoration: none;
  border-radius: 8px;
  font-weight: 600;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(0,92,197,0.3);
  margin-top: 1rem;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(0,92,197,0.4);
  background: linear-gradient(135deg, #0047a0 0%, #051d3b 100%);
}

a.btn-primary,
a.btn-primary:hover,
a.btn-primary:focus,
a.btn-primary:active {
  color: #ffffff !important;
  text-decoration: none !important;
}

/* Links */
a {
  color: #005cc5;
  text-decoration: none;
  transition: color 0.2s ease;
}

a:hover {
  color: #0a2e57;
  text-decoration: underline;
}

/* Mobile optimizations */
@media (max-width: 768px) {
  .hero-intro {
    padding: 1.5rem;
    margin-bottom: 2rem;
  }

  .section-title {
    font-size: 1.75rem;
  }

  .tsap-contents h2 {
    font-size: 1.6rem;
  }

  .contents-grid {
    grid-template-columns: 1fr;
    gap: 0.75rem;
  }

  .content-link {
    padding: 1rem 1.25rem;
  }

  .article-card,
  .about-card,
  .licence-card {
    padding: 1.5rem;
  }
}

@media (max-width: 480px) {
  .hero-intro {
    padding: 1.25rem;
  }

  .section-title {
    font-size: 1.5rem;
  }

  .article-card,
  .about-card,
  .licence-card {
    padding: 1.25rem;
  }

  .content-link {
    padding: 0.85rem 1rem;
    font-size: 0.95rem;
  }

  .link-icon {
    font-size: 1.25rem;
  }
}
  /* ========================================
   DARK MODE
   ======================================== */

body.tsap-dark-mode .hero-intro,
body.tsap-dark-mode .about-card,
body.tsap-dark-mode .licence-card,
body.tsap-dark-mode .article-card {
  background: #1f2937 !important;
}

body.tsap-dark-mode .hero-intro p,
body.tsap-dark-mode .article-card p,
body.tsap-dark-mode .about-card p,
body.tsap-dark-mode .licence-card p,
body.tsap-dark-mode .about-card li {
  color: #e5e7eb !important;
}

body.tsap-dark-mode .hero-intro strong,
body.tsap-dark-mode .section-title,
body.tsap-dark-mode .tsap-contents h2 {
  color: #f3f4f6 !important;
}

body.tsap-dark-mode .content-link {
  background: #1f2937 !important;
  color: #e5e7eb !important;
  border-color: #374151 !important;
}

body.tsap-dark-mode .content-link:hover {
  background: #2b3a4f !important;
  border-color: #60a5fa !important;
}

/* 30th anniversary and TSAP 3.0 home feature
   Follows the site's standard card, colour and dark-mode tokens. */
.tsap-anniversary-feature {
  margin: 0 auto 1.8rem;
  padding: clamp(1.25rem, 3vw, 2rem);
  background: var(--bg-surface);
  color: var(--text-main);
  border: 1px solid var(--border-main);
  border-left: 5px solid #005cc5;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.tsap-anniversary-feature__kicker {
  margin: 0 0 0.45rem;
  color: var(--link-color);
  font-size: 0.78rem;
  font-weight: 650;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.tsap-anniversary-feature h2 {
  margin: 0 0 0.8rem;
  padding: 0;
  border: 0;
  color: var(--text-heading);
  font-family: inherit;
  font-size: clamp(1.45rem, 3.2vw, 2rem);
  line-height: 1.3;
}

.tsap-anniversary-feature p {
  margin: 0;
  color: var(--text-main);
  line-height: 1.7;
}

.tsap-anniversary-feature__links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem 1.25rem;
  margin-top: 1rem;
}

.tsap-anniversary-feature__links a {
  color: var(--link-color);
  font-weight: 600;
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 3px;
}

.tsap-anniversary-feature__links a:hover {
  color: var(--link-hover);
}

.tsap-anniversary-feature__links a:focus-visible {
  outline: 2px solid var(--link-color);
  outline-offset: 4px;
  border-radius: 2px;
}

body.tsap-dark-mode .tsap-anniversary-feature {
  background: var(--bg-surface) !important;
  color: var(--text-main) !important;
  border-color: var(--border-main) !important;
  border-left-color: #60a5fa !important;
  box-shadow: none;
}

body.tsap-dark-mode .tsap-anniversary-feature__kicker,
body.tsap-dark-mode .tsap-anniversary-feature__links a {
  color: var(--link-color) !important;
}

body.tsap-dark-mode .tsap-anniversary-feature h2 {
  color: var(--text-heading) !important;
}

body.tsap-dark-mode .tsap-anniversary-feature p {
  color: var(--text-main) !important;
}

body.tsap-dark-mode .tsap-anniversary-feature__links a:hover {
  color: var(--link-hover) !important;
}

@media (max-width: 600px) {
  .tsap-anniversary-feature {
    margin-bottom: 1.5rem;
    padding: 1.15rem;
    border-radius: 12px;
  }

  .tsap-anniversary-feature__links {
    display: grid;
    grid-template-columns: 1fr;
    gap: 0.65rem;
  }

  .tsap-anniversary-feature__links a {
    width: fit-content;
    max-width: 100%;
    line-height: 1.5;
  }
}
</style>
