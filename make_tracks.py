import sys
sys.path.append(r"F:\ICADIS 2028\website")
from template import render_page
from data import TRACKS

def build():
    track_blocks = []
    for tr_id, tr_title, topics in TRACKS:
        t_items = "".join([f'<li class="topic-item"><span class="topic-bullet">&bull;</span><span>{t}</span></li>' for t in topics])
        track_blocks.append(f"""
        <div class="track-card-full">
          <div class="track-card-header">
            <div class="track-card-header-left">
              <span class="track-badge">{tr_id}</span>
              <h3 class="track-card-title">{tr_title}</h3>
            </div>
            <a href="submission.html" class="btn btn-sm btn-accent track-submit-btn">Submit to {tr_id} &rarr;</a>
          </div>
          <div class="track-card-body">
            <div class="track-topics-label">
              <span class="track-topics-indicator"></span>
              <span>Topics of Interest Include (but are not limited to):</span>
            </div>
            <ul class="track-topics-grid">
              {t_items}
            </ul>
          </div>
        </div>
        """)
    tracks_html = "\n".join(track_blocks)

    body = f"""
  <div class="page-banner">
    <div class="container page-banner-content">
      <div>
        <h1>Call for Papers &amp; Technical Tracks</h1>
        <div class="breadcrumbs">
          <a href="index.html">Home</a> &gt; <span>Call for Papers</span>
        </div>
      </div>
      <div style="font-size: 0.9rem; color: #fbbf24; font-weight: 600;">
        Full Paper Submission Closes: 30 September 2027
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="section-header">
        <div class="section-subtitle">Conference Overview &amp; Scope</div>
        <h2 class="section-title">Invitation for Original Research Submissions</h2>
        <div class="title-underline"></div>
        <p class="section-desc">
          Researchers, academicians, industry professionals, postgraduate students, and research scholars are cordially invited to submit original, unpublished research papers addressing the themes and topics of ICADIS 2028.
        </p>
      </div>

      <div class="notice-box">
        <svg width="22" height="22" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd"/></svg>
        <div>
          <strong>Submission Integrity:</strong> All submitted papers will undergo a rigorous double-blind peer-review process based on originality, technical quality, depth, relevance, and research contribution. Overall similarity index must be strictly below 20% (with no individual source &gt;3%).
        </div>
      </div>

      <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem; margin-bottom: 2rem;">
        <div>
          <h3 style="font-size: 1.3rem; font-weight: 800; color: var(--primary);">Conference Technical Tracks (Tracks 1 – 5)</h3>
          <p style="font-size: 0.88rem; color: var(--text-muted);">Explore the multidisciplinary scope and select the most fitting track for your submission.</p>
        </div>
        <div style="display: flex; gap: 0.75rem;">
          <a href="assets/IEEE conference-template.docx" download class="btn btn-sm btn-outline-primary">📄 Word Template</a>
          <a href="assets/IEEE Conference-LaTeX-template.zip" download class="btn btn-sm btn-outline-primary">📦 LaTeX Template</a>
          <a href="submission.html" class="btn btn-sm btn-accent">Submit Paper Online</a>
        </div>
      </div>

      {tracks_html}

      <div class="card card-dark" style="background: linear-gradient(135deg, #091a2c, #0f2b48); color: #ffffff; text-align: center; padding: 3rem 2rem; margin-top: 2rem;">
        <h3 style="font-size: 1.6rem; font-weight: 800; color: #ffffff; margin-bottom: 0.75rem;">Ready to Share Your Breakthrough Research?</h3>
        <p style="color: #f1f5f9 !important; max-width: 650px; margin: 0 auto 1.5rem; font-size: 0.95rem;">
          Join scholars and innovators from around the world at Santhiram Engineering College, Nandyal for ICADIS 2028.
        </p>
        <div style="display: flex; justify-content: center; gap: 1rem; flex-wrap: wrap;">
          <a href="submission.html" class="btn btn-lg btn-accent" style="background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%) !important; color: #091a2c !important; font-weight: 800; border: none; text-decoration: none;">Submit Manuscript via CMT</a>
          <a href="dates-registration.html" class="btn btn-lg btn-outline-white" style="background: rgba(255, 255, 255, 0.15) !important; color: #ffffff !important; border: 1.5px solid rgba(255, 255, 255, 0.45) !important; text-decoration: none; font-weight: 700;">Registration Fees &amp; Dates</a>
        </div>
      </div>
    </div>
  </section>
"""
    render_page("tracks.html", "Call for Papers & Technical Tracks", "tracks", body)

build()