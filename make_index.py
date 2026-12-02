import sys
sys.path.append(r"F:\ICADIS 2028\website")
from template import render_page
from data import TRACKS, DATES

def build():
    # Timeline HTML
    tl_cards = []
    for title, dt, hl, desc in DATES:
        c_class = "timeline-card highlight" if hl else "timeline-card"
        badge = '<div style="font-size: 0.65rem; font-weight: 800; color: #b45309; margin-bottom: 0.25rem;">TARGET</div>' if hl else ""
        tl_cards.append(f"""
        <div class="{c_class}">
          <div class="timeline-icon">
            <svg width="22" height="22" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M6 2a1 1 0 00-1 1v1H4a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V6a2 2 0 00-2-2h-1V3a1 1 0 10-2 0v1H7V3a1 1 0 00-1-1zm0 5a1 1 0 000 2h8a1 1 0 100-2H6z" clip-rule="evenodd"/></svg>
          </div>
          {badge}
          <div class="timeline-title">{title}</div>
          <div class="timeline-date">{dt}</div>
        </div>
        """)
    timeline_html = "\n".join(tl_cards)

    # Tracks HTML
    tr_cards = []
    for tr_id, tr_title, topics in TRACKS:
        t_items = "".join([f'<li class="topic-item"><span class="topic-bullet">&bull;</span><span>{t}</span></li>' for t in topics[:5]])
        tr_cards.append(f"""
        <div class="track-card">
          <div class="track-header">
            <span class="track-number">{tr_id}</span>
            <h3 class="track-title">{tr_title}</h3>
          </div>
          <ul class="topic-list">
            {t_items}
          </ul>
        </div>
        """)
    tracks_html = "\n".join(tr_cards)

    body = f"""
  <!-- Hero Section -->
  <section class="hero">
    <div class="container hero-grid">
      <div class="hero-left">
        <div class="hero-edition-pill"><span>✨ 1st International Conference • Hybrid Mode</span></div>
        <div class="hero-acronym-banner">
          <span class="acronym-main">ICADIS</span>
          <span class="acronym-year">2028</span>
        </div>
        <div class="hero-title-prefix">International Conference on</div>
        <h1 class="hero-title">Advanced Computing, Data Science and Intelligent Systems</h1>
        <div class="hero-meta">
          <div class="hero-meta-item">
            <svg width="20" height="20" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M6 2a1 1 0 00-1 1v1H4a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V6a2 2 0 00-2-2h-1V3a1 1 0 10-2 0v1H7V3a1 1 0 00-1-1zm0 5a1 1 0 000 2h8a1 1 0 100-2H6z" clip-rule="evenodd"/></svg>
            <span><strong>Conference Dates:</strong> 12th &amp; 13th February 2028</span>
          </div>
          <div class="hero-meta-item">
            <svg width="20" height="20" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M5.05 4.05a7 7 0 119.9 9.9L10 18.9l-4.95-4.95a7 7 0 010-9.9zM10 11a2 2 0 100-4 2 2 0 000 4z" clip-rule="evenodd"/></svg>
            <span><strong>Venue:</strong> Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India</span>
          </div>
          <div class="hero-meta-item">
            <svg width="20" height="20" fill="currentColor" viewBox="0 0 20 20"><path d="M10.394 2.08a1 1 0 00-.788 0l-7 3a1 1 0 000 1.84L5.25 8.051a10.97 10.97 0 010 3.898L2.606 13.08a1 1 0 000 1.84l7 3a1 1 0 00.788 0l7-3a1 1 0 000-1.84l-2.644-1.131a10.97 10.97 0 010-3.898l2.644-1.131a1 1 0 000-1.84l-7-3z"/></svg>
            <span><strong>Organized by:</strong> Department of Computer Science and Engineering</span>
          </div>
        </div>
        <div class="hero-buttons">
          <a href="submission.html" class="btn btn-lg btn-accent" style="background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%) !important; color: #091a2c !important; font-weight: 800; border: none; text-decoration: none;">Submit Paper Online</a>
          <a href="tracks.html" class="btn btn-lg btn-outline-white" style="background: rgba(255, 255, 255, 0.15) !important; color: #ffffff !important; border: 1.5px solid rgba(255, 255, 255, 0.45) !important; text-decoration: none; font-weight: 700;">Explore Tracks</a>
          <a href="dates-registration.html" class="btn btn-lg btn-primary" style="background: linear-gradient(135deg, #1d4ed8 0%, #1e40af 100%) !important; color: #ffffff !important; border: 1px solid #1d4ed8; text-decoration: none;">Register Now</a>
        </div>
      </div>
      <div class="hero-right">
        <div class="hero-card">
          <h3>
            <svg width="20" height="20" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/></svg>
            Paper Submission Closes In
          </h3>
          <div class="hero-card-desc">Deadline: 30 September 2027 (23:59 IST)</div>
          <div class="countdown-grid">
            <div class="countdown-box"><div class="countdown-value" id="cd-days">--</div><div class="countdown-label">Days</div></div>
            <div class="countdown-box"><div class="countdown-value" id="cd-hours">--</div><div class="countdown-label">Hours</div></div>
            <div class="countdown-box"><div class="countdown-value" id="cd-mins">--</div><div class="countdown-label">Mins</div></div>
            <div class="countdown-box"><div class="countdown-value" id="cd-secs">--</div><div class="countdown-label">Secs</div></div>
          </div>
          <div class="hero-quick-dates">
            <div class="quick-date-row"><span class="label">Full Paper Submission:</span><span class="date">30 Sep 2027</span></div>
            <div class="quick-date-row"><span class="label">Review Notification:</span><span class="date">15 Nov 2027</span></div>
            <div class="quick-date-row"><span class="label">Early Registration:</span><span class="date">20 Dec 2027</span></div>
            <div class="quick-date-row"><span class="label">Conference Dates:</span><span class="date">12–13 Feb 2028</span></div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- About Overview Section -->
  <section class="section" style="padding-bottom: 2.25rem;">
    <div class="container">
      <div class="section-header">
        <div class="section-subtitle">Welcome to ICADIS 2028</div>
        <h2 class="section-title">Advancing Frontiers in Computing &amp; Intelligent Technologies</h2>
        <div class="title-underline"></div>
        <p class="section-desc">
          International Conference on Advanced Computing, Data Science and Intelligent Systems (ICADIS 2028) brings together international experts, researchers, and engineers to share cutting-edge breakthroughs.
        </p>
      </div>

      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 2rem;">
        <div class="card">
          <div class="card-title">
            <svg width="24" height="24" fill="#1d4ed8" viewBox="0 0 20 20"><path d="M10.394 2.08a1 1 0 00-.788 0l-7 3a1 1 0 000 1.84L5.25 8.051a10.97 10.97 0 010 3.898L2.606 13.08a1 1 0 000 1.84l7 3a1 1 0 00.788 0l7-3a1 1 0 000-1.84l-2.644-1.131a10.97 10.97 0 010-3.898l2.644-1.131a1 1 0 000-1.84l-7-3z"/></svg>
            About The Conference
          </div>
          <p style="font-size: 0.92rem; color: #0f172a; font-weight: 500; margin-bottom: 1rem;">
            ICADIS 2028 focuses on emerging developments in Advanced Computing, Data Science, Artificial Intelligence, Machine Learning, Generative AI, Cybersecurity, Cloud Computing, IoT, and multidisciplinary intelligent engineering applications.
          </p>
          <a href="about.html#conference" class="btn btn-sm btn-outline-primary">Read More &rarr;</a>
        </div>

        <div class="card">
          <div class="card-title">
            <svg width="24" height="24" fill="#d97706" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M4 4a2 2 0 012-2h8a2 2 0 012 2v12a1 1 0 110 2h-3a1 1 0 01-1-1v-2a1 1 0 00-1-1H9a1 1 0 00-1 1v2a1 1 0 01-1 1H4a1 1 0 110-2V4zm3 1h2v2H7V5zm2 4H7v2h2V9zm2-4h2v2h-2V5zm2 4h-2v2h2V9z" clip-rule="evenodd"/></svg>
            About Santhiram Engineering College
          </div>
          <p style="font-size: 0.92rem; color: #0f172a; font-weight: 500; margin-bottom: 1rem;">
            Autonomous premier institution in Nandyal, Andhra Pradesh, permanently affiliated to JNTUA and accredited by NBA and NAAC. Offers state-of-the-art research hubs and academic infrastructure.
          </p>
          <a href="about.html#college" class="btn btn-sm btn-outline-primary">Campus Profile &rarr;</a>
        </div>

        <div class="card">
          <div class="card-title">
            <svg width="24" height="24" fill="#0369a1" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M3 5a2 2 0 012-2h10a2 2 0 012 2v8a2 2 0 01-2 2h-2.22l.123.489.804.804A1 1 0 0113 18H7a1 1 0 01-.707-1.707l.804-.804L7.22 15H5a2 2 0 01-2-2V5zm5.771 7H5V5h10v7H8.771z" clip-rule="evenodd"/></svg>
            Department of CSE
          </div>
          <p style="font-size: 0.92rem; color: #0f172a; font-weight: 500; margin-bottom: 1rem;">
            Established in 2007 with NBA Accreditation, 400 networked computers, NVIDIA Embedded AI Lab, Texas Instruments Lab, AWS Academy, and M.Tech in CSE &amp; AIML.
          </p>
          <a href="about.html#department" class="btn btn-sm btn-outline-primary">Department Details &rarr;</a>
        </div>
      </div>

      <div class="stats-banner">
        <div class="stats-grid">
          <div class="stat-item">
            <h3 class="stat-num">5</h3>
            <p class="stat-label">Major Technical Tracks</p>
          </div>
          <div class="stat-item">
            <h3 class="stat-num">50+</h3>
            <p class="stat-label">Research Topics Covered</p>
          </div>
          <div class="stat-item">
            <h3 class="stat-num">10+</h3>
            <p class="stat-label">Keynote &amp; Invited Talks</p>
          </div>
          <div class="stat-item">
            <h3 class="stat-num">100%</h3>
            <p class="stat-label">Double-Blind Peer Review</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Important Dates Timeline -->
  <section class="section section-alt" id="dates-timeline" style="padding-top: 2.5rem;">
    <div class="container">
      <div class="section-header">
        <div class="section-subtitle">Conference Milestones</div>
        <h2 class="section-title">Important Dates</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Mark key submission and registration deadlines on your calendar.</p>
      </div>
      <div class="dates-timeline">
        {timeline_html}
      </div>
    </div>
  </section>

  <!-- Technical Tracks Preview -->
  <section class="section" id="tracks">
    <div class="container">
      <div class="section-header">
        <div class="section-subtitle">Scope &amp; Domains</div>
        <h2 class="section-title">Conference Technical Tracks</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Original research manuscripts are invited across five specialized conference tracks.</p>
      </div>
      <div class="tracks-grid">
        {tracks_html}
      </div>
      <div style="text-align: center; margin-top: 2.5rem;">
        <a href="tracks.html" class="btn btn-primary">View Detailed Track Topics &rarr;</a>
      </div>
    </div>
  </section>


  <!-- Venue & Location Map Teaser on Homepage -->
  <section class="section" id="venue-location">
    <div class="container">
      <div class="section-header">
        <div class="section-subtitle">Conference Venue</div>
        <h2 class="section-title">Host Campus &amp; Location Map</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Join us in person at Santhiram Engineering College (Autonomous), located directly on National Highway 40 in Nandyal, Andhra Pradesh.</p>
      </div>

      <div class="card" style="padding: 2rem;">
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 2rem; align-items: center;">
          <div>
            <span class="badge-tag badge-edition" style="margin-bottom: 0.75rem;">Venue &amp; Host Campus</span>
            <h3 style="font-size: 1.4rem; font-weight: 800; color: var(--primary); margin-bottom: 0.75rem;">
              Santhiram Engineering College (Autonomous)
            </h3>
            <p style="font-size: 0.92rem; color: #0f172a; font-weight: 500; line-height: 1.7; margin-bottom: 1.25rem;">
              NH-40, Nerawada Cross Roads, Nandyal - 518501, Andhra Pradesh, India.<br>
              Situated amidst scenic surroundings, featuring air-conditioned auditoriums, advanced NVIDIA AI labs, and seamless transit links.
            </p>
            <div style="display: flex; gap: 0.75rem; flex-wrap: wrap;">
              <a href="venue-tourism.html#venue" class="btn btn-sm btn-primary">Campus &amp; Travel Guide &rarr;</a>
              <a href="https://maps.google.com/?q=Santhiram+Engineering+College+Nandyal" target="_blank" rel="noopener" class="btn btn-sm btn-outline-primary">📍 Open in Google Maps</a>
            </div>
          </div>

          <div style="width: 100%; height: 260px; border-radius: var(--radius-md); overflow: hidden; border: 1px solid var(--border); box-shadow: var(--shadow-sm);">
            <iframe 
              src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3851.340277873279!2d78.43265747511475!3d15.485189885116773!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3bb5a52869507117%3A0xe74e92ebdb5817c8!2sSanthiram%20Engineering%20College!5e0!3m2!1sen!2sin!4v1700000000000!5m2!1sen!2sin" 
              width="100%" 
              height="100%" 
              style="border:0;" 
              allowfullscreen="" 
              loading="lazy" 
              referrerpolicy="no-referrer-when-downgrade">
            </iframe>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Download Center -->
  <section class="section section-alt">
    <div class="container">
      <div class="card card-dark" style="background: linear-gradient(135deg, #091a2c, #134074); color: #ffffff;">
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 2rem; align-items: center;">
          <div>
            <h3 style="font-size: 1.6rem; font-weight: 800; margin-bottom: 0.75rem; color: #ffffff;">
              Ready to Submit Your Research?
            </h3>
            <p style="font-size: 0.95rem; color: #f1f5f9 !important; margin-bottom: 1.25rem;">
              Download the official IEEE manuscript templates directly and prepare your submission according to the author guidelines.
            </p>
            <div style="display: flex; gap: 0.75rem; flex-wrap: wrap;">
              <a href="assets/IEEE conference-template.docx" download class="btn btn-sm btn-outline-white">
                📥 Download IEEE Word Template (.docx)
              </a>
              <a href="assets/IEEE Conference-LaTeX-template.zip" download class="btn btn-sm btn-outline-white">
                📦 Download IEEE LaTeX Template (.zip)
              </a>
            </div>
          </div>
          <div style="text-align: center; background: rgba(255, 255, 255, 0.08); padding: 1.75rem; border-radius: var(--radius-md); border: 1px solid rgba(255, 255, 255, 0.15);">
            <div style="font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.05em; color: #fbbf24; font-weight: 700; margin-bottom: 0.4rem;">Online Submission Portal</div>
            <div style="font-size: 1.15rem; font-weight: 700; color: #ffffff; margin-bottom: 1rem;">Microsoft Conference Management Toolkit (CMT)</div>
            <a href="submission.html" class="btn btn-accent btn-lg" style="width: 100%;">Submit Paper &rarr;</a>
          </div>
        </div>
      </div>
    </div>
  </section>
"""
    render_page("index.html", "International Conference on Advanced Computing, Data Science and Intelligent Systems", "home", body)

build()