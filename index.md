---
layout: splash
author_profile: false
title: "Rawka Agrawal & Company, chartered accountants in Indore"
description: "Chartered accountancy firm in Indore since 1979. Direct taxation, assessment and tribunal work, audit, ITR and TDS filing, bookkeeping and consultancy."
---

<section class="hero rac-full"><div class="wrap">
<p class="eyebrow">Since 1979, Indore, Madhya Pradesh</p>
<h1>Direct taxation, audit <em>and advisory</em></h1>
<p class="lede">A chartered accountancy practice built over four decades, with direct taxation at its core, covering return filing, scrutiny assessment and tribunal proceedings, alongside audit, bookkeeping and consultancy.</p>
<div class="actions"><a class="btn gold" href="{{ '/services/' | relative_url }}">Explore services</a><a class="btn ghost" href="{{ '/contact/' | relative_url }}">Contact the firm</a></div>
<div class="hero-meta"><div><strong>1979</strong><span>Established in Indore</span></div><div><strong>Direct tax</strong><span>Assessment to tribunal</span></div><div><strong>Audit</strong><span>Statutory, bank &amp; internal</span></div></div>
</div></section>

<section class="block"><div class="wrap">
<div class="section-head"><p class="kicker">What we do</p><h2>Focused services, handled with rigour</h2><p>Our work is concentrated where the firm has depth: direct taxation, assurance and the accounting discipline that supports both.</p></div>
<div class="grid">
<article class="card"><span class="num">01</span><h3>Direct tax and assessments</h3><p>Income tax scrutiny and assessment proceedings, appellate and tribunal related work, and direct tax consultancy.</p></article>
<article class="card"><span class="num">02</span><h3>Audit and assurance</h3><p>Statutory audit, bank branch audit, concurrent audit and internal audit, conducted to professional standards.</p></article>
<article class="card"><span class="num">03</span><h3>Returns and compliance</h3><p>Income tax return filing and TDS return filing, prepared accurately and filed within statutory timelines.</p></article>
<article class="card"><span class="num">04</span><h3>Bookkeeping</h3><p>Systematic books of account that keep financial records ready for audit and for decisions through the year.</p></article>
<article class="card"><span class="num">05</span><h3>Consultancy</h3><p>Practical financial and tax consultancy grounded in the firm’s long experience of Indian direct tax law.</p></article>
<article class="card"><span class="num">06</span><h3>Tax scrutiny support</h3><p>Documentation, replies and representation support when a return is selected for scrutiny or reassessment.</p></article>
</div></div></section>

<section class="block alt rac-full"><div class="wrap split">
<div><p class="kicker">The firm</p><h2>Four decades of practice in Indore</h2><p>Established in 1979, Rawka Agrawal &amp; Company has served clients from its office at Chetak Centre, RNT Marg, Indore. The practice is led by its partners and supported by a professional team of accountants and article assistants.</p><p><a class="btn navy" href="{{ '/about/' | relative_url }}">About the firm</a></p></div>
<div class="principles">
<div><span>I</span><div><b>Depth in direct tax</b><p>Return filing, assessment and tribunal work are handled under one roof.</p></div></div>
<div><span>II</span><div><b>Led by partners</b><p>Engagements are overseen by the firm’s partners, not handed off without supervision.</p></div></div>
<div><span>III</span><div><b>Documentation discipline</b><p>Records maintained so that assessments and audits are answered from evidence, not memory.</p></div></div>
</div></div></section>

<section class="block" id="insights"><div class="wrap">
<div class="section-head"><p class="kicker">Insights</p><h2>Recent tax and regulatory updates</h2><p>Selected updates relevant to direct taxation, audit and corporate law.</p></div>
<div class="grid">
{% assign shown = 0 %}
{% for post in site.posts %}
  {% if shown < 6 %}
    {% assign title_down = post.title | downcase %}
    {% unless title_down contains "goods and services tax" or title_down contains "goods & services tax" or title_down contains "gst" %}
      {% assign parts = post.title | split: "|" %}
      {% assign category = parts[0] | strip | replace: "Corporate Law", "Corporate law" | replace: "Income Tax", "Income tax" | replace: "Fema", "FEMA" %}
      {% if parts.size > 1 %}
        {% assign headline = post.title | remove_first: parts[0] | remove_first: "|" | strip %}
      {% else %}
        {% assign category = "Insight" %}
        {% assign headline = post.title %}
      {% endif %}
      <a class="insight" href="{{ post.url | relative_url }}">
        <div class="meta"><span>{{ category }}</span><time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%d %b %Y" }}</time></div>
        <h3>{{ headline }}</h3>
        <span class="read">Read insight</span>
      </a>
      {% assign shown = shown | plus: 1 %}
    {% endunless %}
  {% endif %}
{% endfor %}
</div></div></section>

<section class="cta-band rac-full"><div class="wrap">
<div><h2>Speak with the firm</h2><p>For direct tax, audit or accounting matters, reach our Indore office by phone or email.</p></div>
<a class="btn gold" href="{{ '/contact/' | relative_url }}">Contact details</a>
</div></section>
