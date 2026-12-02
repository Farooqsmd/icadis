import sys
sys.path.append(r"F:\ICADIS 2028\website")
from template import render_page

def build():
    speakers = [
        ("Keynote Speaker 1", "Prof. (Dr.) International Keynote Speaker", "Distinguished Professor, School of Computing", "Leading International Research University", "Keynote: Next-Gen Generative AI & Foundation Models"),
        ("Keynote Speaker 2", "Prof. (Dr.) National Academician", "Professor & Senior IEEE Fellow", "Indian Institute of Technology (IIT)", "Keynote: High-Performance Data Science & Large-scale Analytics"),
        ("Keynote Speaker 3", "Dr. Cybersecurity & Cryptography Specialist", "Chief Research Scientist & IEEE Senior Member", "Premier National Research Laboratory", "Keynote: Trustworthy Autonomous Systems & Zero-Day Threat Resilience"),
        ("Keynote Speaker 4", "Dr. Industry Technology Leader", "Principal Architect - AI & Cloud Solutions", "Global Technology Enterprise", "Keynote: Edge AI & Intelligent Multidisciplinary Industry 4.0 Applications"),
    ]

    cards = []
    for sp_id, name, title, affil, talk in speakers:
        cards.append(f"""
        <div class="speaker-card">
          <div class="speaker-image-wrap">
            <div class="speaker-avatar-placeholder">
              <svg width="48" height="48" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 9a3 3 0 100-6 3 3 0 000 6zm-7 9a7 7 0 1114 0H3z" clip-rule="evenodd"/></svg>
            </div>
          </div>
          <div class="speaker-details">
            <div class="speaker-name">{name}</div>
            <div class="speaker-title">{title}</div>
            <div class="speaker-affil">{affil}</div>
            <div class="speaker-topic">
              <strong>Talk Topic:</strong> {talk}
            </div>
          </div>
        </div>
        """)
    speakers_html = "\n".join(cards)

    body = f"""
  <div class="page-banner">
    <div class="container page-banner-content">
      <div>
        <h1>Keynote &amp; Invited Speakers</h1>
        <div class="breadcrumbs">
          <a href="index.html">Home</a> &gt; <span>Keynote Speakers</span>
        </div>
      </div>
      <div style="font-size: 0.9rem; color: #fbbf24; font-weight: 600;">
        World-Renowned Scholars &amp; Industry Innovators
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="section-header">
        <div class="section-subtitle">Distinguished Guests</div>
        <h2 class="section-title">Keynote Speakers</h2>
        <div class="title-underline"></div>
        <p class="section-desc">
          ICADIS 2028 features plenary talks and keynote addresses by internationally recognized researchers and pioneers across the conference tracks.
        </p>
      </div>

      <div class="speakers-grid">
        {speakers_html}
      </div>

      <div class="notice-box" style="margin-top: 3.5rem;">
        <svg width="22" height="22" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd"/></svg>
        <div>
          <strong>Speaker Lineup Updates:</strong> Additional international keynote speakers and session chairs are being finalized. Detailed speaker profiles, abstracts, and session schedules will be published prior to the conference announcement date.
        </div>
      </div>
    </div>
  </section>
"""
    render_page("speakers.html", "Keynote Speakers", "speakers", body)

build()