# template.py - Shared layout for ICADIS 2028 website
import os

OUT_DIR = r"F:\ICADIS 2028\website"

def page_header(title, active_page="home"):
    nav_items = [
        ("index.html", "home", "Home", None),
        ("about.html", "about", "About", None),
        ("committee.html", "committee", "Committees", None),
        ("tracks.html", "tracks", "Call for Papers", None),
        ("submission.html", "submission", "Submission", None),
        ("dates-registration.html", "registration", "Registration", None),
        ("speakers.html", "speakers", "Speakers", None),
        ("venue-tourism.html", "venue", "Venue & Travel", None),
        ("contact.html", "contact", "Contact", None),
    ]

    menu_lines = []
    for url, key, label, submenu in nav_items:
        is_active = "active" if active_page == key else ""
        if submenu:
            sub_links = "".join([f'<a href="{s_url}" class="dropdown-item">{s_label}</a>' for s_url, s_label in submenu])
            menu_lines.append(f'''
            <li class="nav-item">
              <a href="{url}" class="nav-link {is_active}">
                {label}
                <svg class="dropdown-arrow" viewBox="0 0 20 20"><path d="M5.293 7.293a1 1 0 011.414 0L10 10.586l3.293-3.293a1 1 0 111.414 1.414l-4 4a1 1 0 01-1.414 0l-4-4a1 1 0 010-1.414z"/></svg>
              </a>
              <div class="dropdown-menu">
                {sub_links}
              </div>
            </li>''')
        else:
            menu_lines.append(f'''
            <li class="nav-item">
              <a href="{url}" class="nav-link {is_active}">{label}</a>
            </li>''')

    nav_markup = "\n".join(menu_lines)

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | ICADIS 2028</title>
  <link rel="icon" type="image/x-icon" href="assets/srec.ico">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <!-- Sleek Utility Top Bar (Single Unified Top Strip) -->
  <div class="top-bar">
    <div class="container">
      <div class="top-bar-left">
        <span class="top-bar-item">📍 Santhiram Engineering College (Autonomous), Nandyal, AP, India</span>
        <span class="top-bar-item">📅 <strong>12–13 February 2028</strong></span>
      </div>
      <div class="top-bar-right">
        <span class="top-bar-deadline">⏰ Submission Closes: 30 Sep 2027</span>
        <a href="mailto:icadis2028@srecnandyal.edu.in">✉️ icadis2028@srecnandyal.edu.in</a>
      </div>
    </div>
  </div>

  <!-- Clean Sleek Main Sticky Navigation -->
  <header class="main-nav">
    <div class="nav-container">
      
      <!-- Combined Institutional & Conference Brand -->
      <a href="index.html" class="nav-brand">
        <img src="assets/srec logo.png" alt="SREC Logo" class="nav-brand-logo" onerror="this.src='assets/SREC Logo Autonomous.jpg'">
        <div class="nav-brand-divider"></div>
        <div class="nav-brand-text">
          <div class="nav-brand-title">ICADIS <span>2028</span></div>
          <div class="nav-brand-sub">Santhiram Engineering College (Autonomous)</div>
        </div>
      </a>

      <!-- Desktop & Tablet Navigation Menu -->
      <ul class="nav-menu" id="navMenu">
        {nav_markup}
        <li class="nav-item mobile-only-actions" style="display: none; padding-top: 1rem; border-top: 1px solid #e2e8f0; margin-top: 0.5rem;">
          <a href="submission.html" class="btn btn-accent" style="width: 100%; margin-bottom: 0.5rem; color: #091a2c; font-weight: 800;">Submit Paper</a>
          <a href="dates-registration.html" class="btn btn-primary" style="width: 100%; color: #fff;">Register Now</a>
        </li>
      </ul>

      <!-- Action Buttons on Right -->
      <div class="nav-actions">
        <a href="submission.html" class="nav-btn-submit">
          <span>Submit Paper</span>
          <svg width="14" height="14" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z" clip-rule="evenodd"/></svg>
        </a>
        <a href="dates-registration.html" class="nav-btn-register">Register</a>
      </div>

      <!-- Mobile Hamburger Button -->
      <button class="mobile-toggle" id="mobileToggle" aria-label="Toggle Navigation">
        ☰
      </button>

    </div>
  </header>
'''

def page_footer():
    return '''
  <!-- Footer -->
  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-col footer-about">
          <h4>ICADIS 2028</h4>
          <p>International Conference on Advanced Computing, Data Science and Intelligent Systems aims to provide an international platform for researchers, academicians, and industry experts to exchange groundbreaking ideas in computing, data analytics, and intelligent systems.</p>
          <div style="font-size: 0.85rem; color: #fbbf24; margin-top: 0.5rem;">
            <strong>Venue:</strong> Santhiram Engineering College (Autonomous), Nandyal - 518501, Andhra Pradesh, India.
          </div>
        </div>

        <div class="footer-col footer-links">
          <h4>Quick Links</h4>
          <ul>
            <li><a href="about.html">About Conference</a></li>
            <li><a href="committee.html">Conference Committee</a></li>
            <li><a href="tracks.html">Call for Papers</a></li>
            <li><a href="submission.html">Paper Submission</a></li>
            <li><a href="speakers.html">Keynote Speakers</a></li>
          </ul>
        </div>

        <div class="footer-col footer-links">
          <h4>Author Desk</h4>
          <ul>
            <li><a href="dates-registration.html#dates">Important Dates</a></li>
            <li><a href="dates-registration.html#fee">Fee Structure</a></li>
            <li><a href="assets/IEEE conference-template.docx" download>IEEE Word Template</a></li>
            <li><a href="assets/IEEE Conference-LaTeX-template.zip" download>IEEE LaTeX Template</a></li>
            <li><a href="venue-tourism.html">How to Reach</a></li>
          </ul>
        </div>

        <div class="footer-col">
          <h4>Contact Secretariat</h4>
          <div class="footer-contact-item">
            <svg width="18" height="18" fill="currentColor" viewBox="0 0 20 20"><path d="M2.003 5.884L10 9.882l7.997-3.998A2 2 0 0016 4H4a2 2 0 00-1.997 1.884z"/><path d="M18 8.118l-8 4-8-4V14a2 2 0 002 2h12a2 2 0 002-2V8.118z"/></svg>
            <a href="mailto:icadis2028@srecnandyal.edu.in" style="color: inherit; text-decoration: none;">icadis2028@srecnandyal.edu.in</a>
          </div>
          <div class="footer-contact-item">
            <svg width="18" height="18" fill="currentColor" viewBox="0 0 20 20"><path d="M2 3a1 1 0 011-1h2.153a1 1 0 01.986.836l.74 4.435a1 1 0 01-.54 1.06l-1.548.773a11.037 11.037 0 006.105 6.105l.774-1.548a1 1 0 011.059-.54l4.435.74a1 1 0 01.836.986V17a1 1 0 01-1 1h-2C7.82 18 2 12.18 2 4V3z"/></svg>
            <span>+91 9885424311</span>
          </div>
          <div class="footer-contact-item">
            <svg width="18" height="18" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M5.05 4.05a7 7 0 119.9 9.9L10 18.9l-4.95-4.95a7 7 0 010-9.9zM10 11a2 2 0 100-4 2 2 0 000 4z" clip-rule="evenodd"/></svg>
            <span>NH-40, Nandyal, Kurnool Dist, Andhra Pradesh - 518501, India</span>
          </div>
        </div>
      </div>

      <div class="footer-bottom">
        <div>&copy; 2028 ICADIS. Organized by Department of CSE, Santhiram Engineering College (Autonomous). All Rights Reserved.</div>
        <div>Fostering Global Academic &amp; Research Excellence</div>
      </div>
    </div>
  </footer>

  <button class="back-to-top" id="backToTop" aria-label="Back to top">↑</button>

  <script src="js/main.js"></script>
</body>
</html>
'''

def render_page(filename, title, active_page, body_content):
    path = os.path.join(OUT_DIR, filename)
    full_html = page_header(title, active_page) + body_content + page_footer()
    with open(path, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Rendered {filename} ({os.path.getsize(path)} bytes)")
