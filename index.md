---
layout: splash
author_profile: false
title: "Rawka Agrawal & Company, chartered accountants in Indore"
description: "Chartered accountancy firm in Indore offering assessment and tribunal work, audit, ITR and TDS filing, bookkeeping and consultancy."
---

<section class="hero rac-full"><div class="wrap">
<p class="eyebrow">Indore, Madhya Pradesh</p>
<h1>Direct taxation, audit <em>and advisory</em></h1>
<p class="lede">Return filing, scrutiny assessment and tribunal proceedings, alongside audit, bookkeeping and consultancy.</p>
<div class="actions"><a class="btn gold" href="{{ '/services/' | relative_url }}">Explore services</a><a class="btn ghost" href="{{ '/contact/' | relative_url }}">Contact the firm</a></div>
<div class="hero-meta"><div><strong>Assessment</strong><span>Scrutiny to tribunal</span></div><div><strong>Audit</strong><span>Statutory, bank and internal</span></div><div><strong>Returns</strong><span>ITR and TDS filing</span></div></div>
</div></section>

<section class="block leadership-home"><div class="wrap">
<div class="section-head compact"><p class="kicker">Leadership</p><h2>Partners</h2></div>
<div class="home-leaders">
<article class="home-leader"><img src="{{ '/assets/images/ca-kailash-agrawal.svg' | relative_url }}" alt="CA Kailash Agrawal, Senior partner" width="480" height="600" loading="lazy"><div><h3>CA Kailash Agrawal</h3><span class="role">Senior partner</span><p>Leadership and oversight of the practice.</p></div></article>
<article class="home-leader"><img src="{{ '/assets/images/ca-sandeep-garg.svg' | relative_url }}" alt="CA Sandeep Garg, Partner" width="480" height="600" loading="lazy"><div><h3>CA Sandeep Garg</h3><span class="role">Partner</span><p>Audit, assessment, return filing and consultancy.</p></div></article>
</div><p class="leadership-link"><a class="btn navy" href="{{ '/about/' | relative_url }}">Meet the team</a></p>
</div></section>

<section class="block"><div class="wrap">
<div class="section-head"><p class="kicker">What we do</p><h2>Focused services, handled with rigour</h2><p>Assurance, compliance and accounting support, handled with care.</p></div>
<div class="grid">
<article class="card"><span class="num">01</span><h3>Assessments and tribunal work</h3><p>Income tax scrutiny and assessment proceedings, appellate work and related consultancy.</p></article>
<article class="card"><span class="num">02</span><h3>Audit and assurance</h3><p>Statutory audit, bank branch audit, concurrent audit and internal audit, conducted to professional standards.</p></article>
<article class="card"><span class="num">03</span><h3>Returns and compliance</h3><p>Income tax return filing and TDS return filing, prepared accurately and filed within statutory timelines.</p></article>
<article class="card"><span class="num">04</span><h3>Bookkeeping</h3><p>Systematic books of account that keep financial records ready for audit and for decisions through the year.</p></article>
<article class="card"><span class="num">05</span><h3>Consultancy</h3><p>Practical financial and tax consultancy for business and compliance decisions.</p></article>
<article class="card"><span class="num">06</span><h3>Tax scrutiny support</h3><p>Documentation, replies and representation support when a return is selected for scrutiny or reassessment.</p></article>
</div></div></section>

<section class="block alt rac-full"><div class="wrap split">
<div><p class="kicker">The firm</p><h2>Partner led practice in Indore</h2><p>Rawka Agrawal &amp; Company has served clients since 1979 from its office at Chetak Centre, RNT Marg, Indore. The practice is supported by a professional team of accountants and article assistants.</p><p><a class="btn navy" href="{{ '/about/' | relative_url }}">About the firm</a></p></div>
<div class="principles">
<div><span>I</span><div><b>Assessment and tribunal work</b><p>Return filing, assessment and tribunal work are handled under one roof.</p></div></div>
<div><span>II</span><div><b>Led by partners</b><p>Engagements are overseen by the firm’s partners, not handed off without supervision.</p></div></div>
<div><span>III</span><div><b>Documentation discipline</b><p>Records maintained so that assessments and audits are answered from evidence, not memory.</p></div></div>
</div></div></section>

<section class="block" id="insights"><div class="wrap">
<div class="section-head"><p class="kicker">Insights</p><h2>Recent tax and regulatory updates</h2><p>Selected updates on taxation, audit and corporate law.</p></div>
<div class="grid">
{% assign shown = 0 %}
{% for post in site.posts %}
{% assign title_down = post.title | downcase %}
{% unless title_down contains "goods and services tax" or title_down contains "goods & services tax" or title_down contains "gst" %}
{% assign parts = post.title | split: "|" %}
{% if parts.size > 1 %}
{% assign category = parts[0] | strip | replace: "Corporate Law", "Corporate law" | replace: "Income Tax", "Income tax" | replace: "Fema", "FEMA" %}
{% assign headline = post.title | remove_first: parts[0] | remove_first: "|" | strip %}
{% else %}
{% assign category = "Insight" %}
{% assign headline = post.title %}
{% endif %}
<a class="insight" href="{{ post.url | relative_url }}"><div class="meta"><span>{{ category }}</span><time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%d %b %Y" }}</time></div><h3>{{ headline }}</h3><span class="read">Read insight</span></a>
{% assign shown = shown | plus: 1 %}
{% if shown == 6 %}{% break %}{% endif %}
{% endunless %}
{% endfor %}
</div><p><a class="btn navy" href="{{ '/posts/' | relative_url }}">View all updates</a></p></div></section>

<section class="cta-band rac-full"><div class="wrap">
<div><h2>Speak with the firm</h2><p>For tax, audit or accounting matters, reach our Indore office by phone or email.</p></div>
<a class="btn gold" href="{{ '/contact/' | relative_url }}">Contact details</a>
</div></section>
