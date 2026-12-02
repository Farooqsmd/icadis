import sys
sys.path.append(r"F:\ICADIS 2028\website")
from template import render_page
from data import TOURISM, HOTELS

def build():
    tour_cards = []
    for t in TOURISM:
        tour_cards.append(f"""
        <div class="attraction-card">
          <div class="attraction-image-box">
            <img src="{t['image']}" alt="{t['name']}" loading="lazy" class="attraction-img">
            <div class="attraction-badges">
              <span class="attraction-tag-badge">{t['tag']}</span>
              <span class="attraction-dist-badge">📍 {t['distance']}</span>
            </div>
          </div>
          <div class="attraction-content">
            <h3 class="attraction-title">{t['name']}</h3>
            <p class="attraction-desc">{t['desc']}</p>
            <div style="margin-top: 1.25rem; padding-top: 0.85rem; border-top: 1px solid #f1f5f9; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.5rem;">
              <a href="https://maps.google.com/?q={t['map_query']}" target="_blank" rel="noopener" class="btn btn-sm btn-outline-primary" style="font-size: 0.8rem; padding: 0.35rem 0.75rem;">
                📍 Open in Google Maps &rarr;
              </a>
              <span style="font-size: 0.78rem; color: #1e293b; font-weight: 600;">Excursion Guide</span>
            </div>
          </div>
        </div>
        """)
    tourism_html = "\n".join(tour_cards)

    hotel_cards = []
    for h in HOTELS:
        amenities_pills = "".join([f'<span style="background: #f1f5f9; color: #0f172a; font-size: 0.76rem; font-weight: 700; padding: 0.2rem 0.55rem; border-radius: 9999px; border: 1px solid #cbd5e1;">✓ {a}</span>' for a in h['amenities']])
        
        hotel_cards.append(f"""
        <div class="card" style="padding: 1.5rem; display: flex; flex-direction: column; justify-content: space-between; border-top: 4px solid {h['tag_color']};">
          <div>
            <div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 0.5rem; margin-bottom: 0.6rem; flex-wrap: wrap;">
              <span style="background: {h['tag_bg']}; color: {h['tag_color']}; font-size: 0.75rem; font-weight: 700; padding: 0.25rem 0.65rem; border-radius: 9999px;">
                {h['tag']}
              </span>
              <span style="font-size: 0.78rem; font-weight: 700; color: #1d4ed8; background: #eff6ff; padding: 0.25rem 0.65rem; border-radius: 9999px; border: 1px solid #bfdbfe;">
                📍 {h['distance']}
              </span>
            </div>
            
            <h3 style="font-size: 1.25rem; font-weight: 800; color: var(--primary); margin-bottom: 0.35rem;">
              {h['name']}
            </h3>
            
            <div style="font-size: 0.85rem; color: #1e293b; font-weight: 500; margin-bottom: 0.85rem; display: flex; align-items: center; gap: 0.35rem;">
              <span>📌</span> <span>{h['location']}</span>
            </div>
            
            <p style="font-size: 0.88rem; color: #0f172a; font-weight: 500; line-height: 1.6; text-align: justify; text-justify: inter-word; margin-bottom: 1rem;">
              {h['desc']}
            </p>
            
            <div style="display: flex; flex-wrap: wrap; gap: 0.35rem; margin-bottom: 1.25rem;">
              {amenities_pills}
            </div>
          </div>
          
          <div style="display: flex; gap: 0.5rem; flex-wrap: wrap; border-top: 1px solid #e2e8f0; padding-top: 1rem; margin-top: auto;">
            <a href="https://www.google.com/maps/search/?api=1&query={h['map_query']}" target="_blank" rel="noopener" class="btn btn-sm btn-outline" style="flex: 1; text-align: center; font-size: 0.82rem; padding: 0.45rem 0.75rem;">
              🗺️ Google Maps
            </a>
            <a href="https://www.google.com/maps/dir/{h['map_query']}/Santhiram+Engineering+College,+NH-40,+Nerawada,+Andhra+Pradesh+518501" target="_blank" rel="noopener" class="btn btn-sm btn-primary" style="flex: 1; text-align: center; font-size: 0.82rem; padding: 0.45rem 0.75rem;">
              🚗 Route to SREC
            </a>
          </div>
        </div>
        """)
    hotels_html = "\n".join(hotel_cards)

    body = f"""
  <div class="page-banner">
    <div class="container page-banner-content">
      <div>
        <h1>Venue, Travel &amp; Tourism</h1>
        <div class="breadcrumbs">
          <a href="index.html">Home</a> &gt; <span>Venue &amp; Tourism</span>
        </div>
      </div>
      <div style="font-size: 0.9rem; color: #fbbf24; font-weight: 600;">
        Nandyal, Andhra Pradesh, India
      </div>
    </div>
  </div>

  <section class="section" id="venue">
    <div class="container">
      <div class="section-header">
        <div class="section-subtitle">Conference Location</div>
        <h2 class="section-title">Santhiram Engineering College (Autonomous)</h2>
        <div class="title-underline"></div>
        <p class="section-desc">A modern, serene campus situated along National Highway 40 in Nandyal, Andhra Pradesh.</p>
      </div>

      <div class="card" style="margin-bottom: 3rem;">
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 2rem;">
          <div>
            <h3 style="font-size: 1.3rem; font-weight: 700; color: var(--primary); margin-bottom: 1rem;">Campus Address</h3>
            <p style="font-size: 0.95rem; color: #0f172a; font-weight: 500; line-height: 1.7; margin-bottom: 1.25rem;">
              <strong>Department of Computer Science and Engineering</strong><br>
              Santhiram Engineering College (Autonomous)<br>
              NH-40, Nerawada Cross Roads, Nandyal - 518501,<br>
              Nandyal District, Andhra Pradesh, India.
            </p>
            <div style="font-size: 0.88rem; color: #1e293b; font-weight: 500; line-height: 1.6;">
              <div>📞 <strong>Phone:</strong> +91 9885424311</div>
              <div>✉️ <strong>Email:</strong> icadis2028@srecnandyal.edu.in</div>
              <div>🌐 <strong>Web:</strong> <a href="https://www.srecnandyal.edu.in" target="_blank" rel="noopener">www.srecnandyal.edu.in</a></div>
            </div>
          </div>
          <div>
            <h3 style="font-size: 1.3rem; font-weight: 700; color: var(--primary); margin-bottom: 1rem;">Campus Facilities</h3>
            <ul style="font-size: 0.92rem; color: #0f172a; font-weight: 500; line-height: 1.8;">
              <li>🏛️ Air-conditioned auditoriums &amp; seminar halls with modern audio-visual infrastructure</li>
              <li>⚡ Campus-wide high-speed Wi-Fi and advanced computing labs</li>
              <li>🍽️ On-campus dining halls, cafeterias, and executive guest rooms</li>
              <li>🛡️ 24/7 security, first-aid medical center, and ambulance support</li>
            </ul>
          </div>
        </div>
      </div>

      
      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 1.5rem; margin-bottom: 3rem;">
        <div style="border-radius: var(--radius-lg); overflow: hidden; box-shadow: var(--shadow-md); border: 1px solid var(--border);">
          <img src="assets/campus-entrance.jpg" alt="SREC Main Entrance Gate" style="width: 100%; height: 260px; object-fit: cover;">
          <div style="padding: 1rem 1.25rem; background: #ffffff;">
            <div style="font-weight: 700; color: var(--primary); font-size: 1.05rem;">Grand Campus Entrance Gate</div>
            <div style="font-size: 0.85rem; color: var(--text-muted); margin-top: 0.25rem;">Located directly along National Highway 40, Nandyal</div>
          </div>
        </div>

        <div style="border-radius: var(--radius-lg); overflow: hidden; box-shadow: var(--shadow-md); border: 1px solid var(--border);">
          <img src="assets/campus-block.jpg" alt="SREC Academic Complex" style="width: 100%; height: 260px; object-fit: cover;">
          <div style="padding: 1rem 1.25rem; background: #ffffff;">
            <div style="font-weight: 700; color: var(--primary); font-size: 1.05rem;">Main Academic Complex &amp; Auditoriums</div>
            <div style="font-size: 0.85rem; color: var(--text-muted); margin-top: 0.25rem;">Host venue for ICADIS 2028 Keynotes &amp; Technical Sessions</div>
          </div>
        </div>
      </div>

      <!-- How to Reach -->
      <div class="section-header" id="reach">
        <div class="section-subtitle">Travel Directions</div>
        <h2 class="section-title">How to Reach Nandyal</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Nandyal is well-connected by road, rail, and air to all major Indian metropolitan hubs.</p>
      </div>

      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1.75rem; margin-bottom: 4rem;">
        <div class="card">
          <div class="card-title">
            <svg width="22" height="22" fill="#1d4ed8" viewBox="0 0 20 20"><path d="M10.894 2.553a1 1 0 00-1.788 0l-7 14a1 1 0 001.169 1.409l5-1.429A1 1 0 009 15.571V11a1 1 0 112 0v4.571a1 1 0 00.725.962l5 1.428a1 1 0 001.17-1.408l-7-14z"/></svg>
            By Air
          </div>
          <ul style="display: flex; flex-direction: column; gap: 0.65rem; font-size: 0.9rem; color: #0f172a; font-weight: 500;">
            <li><strong>Kurnool Airport (KJB):</strong> ~55 km from campus. Flights from Bengaluru, Chennai, and Visakhapatnam.</li>
            <li><strong>Hyderabad Airport (HYD):</strong> ~260 km via 4-lane NH-44/NH-40 highway (~3.5 hours drive).</li>
            <li><strong>Bengaluru Airport (BLR):</strong> ~330 km via NH-44/NH-40 (~5 hours drive).</li>
          </ul>
        </div>

        <div class="card">
          <div class="card-title">
            <svg width="22" height="22" fill="#d97706" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M3 4a1 1 0 011-1h12a1 1 0 011 1v2a1 1 0 01-1 1H4a1 1 0 01-1-1V4zm1 4h12v6H4V8zm2 8a1 1 0 100 2h8a1 1 0 100-2H6z" clip-rule="evenodd"/></svg>
            By Train
          </div>
          <ul style="display: flex; flex-direction: column; gap: 0.65rem; font-size: 0.9rem; color: #0f172a; font-weight: 500;">
            <li><strong>Nandyal Railway Junction (NDL):</strong> ~12 km from the campus.</li>
            <li>Connected by direct express and superfast trains from Hyderabad, Bengaluru, Vijayawada, Guntur, Tirupati, and Chennai.</li>
            <li>City buses, cabs, and auto-rickshaws are available round-the-clock from station to college.</li>
          </ul>
        </div>

        <div class="card">
          <div class="card-title">
            <svg width="22" height="22" fill="#047857" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M12 1.586l-4 4v12.828l4-4V1.586zM3.707 3.293A1 1 0 002 4v10a1 1 0 00.293.707L6 18.414V5.586L3.707 3.293zM14 5.586v12.828l3.707-3.707A1 1 0 0018 14V4a1 1 0 00-1.707-.707L14 5.586z" clip-rule="evenodd"/></svg>
            By Road
          </div>
          <ul style="display: flex; flex-direction: column; gap: 0.65rem; font-size: 0.9rem; color: #0f172a; font-weight: 500;">
            <li>Located right on <strong>National Highway 40 (NH-40)</strong>.</li>
            <li>Frequent APSRTC and private luxury buses connect Nandyal with Hyderabad, Bengaluru, Tirupati, and Vijayawada.</li>
            <li>Designated college bus stop at Nerawada Cross Roads.</li>
          </ul>
        </div>
      </div>

      
      <!-- Interactive Location Map Card -->
      <div class="card" style="margin-bottom: 3.5rem; padding: 2rem;">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem; margin-bottom: 1.5rem;">
          <div>
            <h3 style="font-size: 1.35rem; font-weight: 700; color: var(--primary); display: flex; align-items: center; gap: 0.5rem; margin: 0;">
              📍 Interactive Location Map &amp; Navigation
            </h3>
            <p style="font-size: 0.88rem; color: var(--text-muted); margin-top: 0.25rem;">
              Santhiram Engineering College (Autonomous), NH-40, Nerawada Cross Roads, Nandyal - 518501, Andhra Pradesh
            </p>
          </div>
          <div style="display: flex; gap: 0.75rem; flex-wrap: wrap;">
            <a href="https://maps.google.com/?q=Santhiram+Engineering+College+Nandyal" target="_blank" rel="noopener" class="btn btn-sm btn-primary">
              🗺️ Open in Google Maps &rarr;
            </a>
            <a href="https://www.google.com/maps/dir//Santhiram+Engineering+College,+NH-40,+Nerawada,+Andhra+Pradesh+518501" target="_blank" rel="noopener" class="btn btn-sm btn-accent">
              🚗 Get Driving Directions &rarr;
            </a>
          </div>
        </div>

        <div style="display: grid; grid-template-columns: 2fr 1fr; gap: 1.75rem; align-items: stretch;">
          <!-- Map Iframe -->
          <div style="width: 100%; height: 380px; border-radius: var(--radius-md); overflow: hidden; border: 1px solid var(--border); box-shadow: var(--shadow-sm);">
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

          <!-- Transit Quick Distances Box -->
          <div style="background: #f8fafc; padding: 1.5rem; border-radius: var(--radius-md); border: 1px solid var(--border); display: flex; flex-direction: column; justify-content: space-between;">
            <div>
              <h4 style="font-size: 1.05rem; font-weight: 700; color: var(--primary); margin-bottom: 1rem; border-bottom: 2px solid var(--accent); padding-bottom: 0.4rem;">
                Transit Key Distances
              </h4>
              <ul style="display: flex; flex-direction: column; gap: 0.85rem; font-size: 0.88rem; color: #0f172a; font-weight: 500;">
                <li style="display: flex; justify-content: space-between;">
                  <span><strong>NH-40 Highway:</strong></span>
                  <span style="color: #1d4ed8; font-weight: 700;">Direct Campus Access</span>
                </li>
                <li style="display: flex; justify-content: space-between;">
                  <span><strong>Nandyal Rly Station:</strong></span>
                  <span style="color: #1d4ed8; font-weight: 700;">~12 km (20 mins)</span>
                </li>
                <li style="display: flex; justify-content: space-between;">
                  <span><strong>Nandyal Bus Stand:</strong></span>
                  <span style="color: #1d4ed8; font-weight: 700;">~11 km (18 mins)</span>
                </li>
                <li style="display: flex; justify-content: space-between;">
                  <span><strong>Kurnool Airport (KJB):</strong></span>
                  <span style="color: #1d4ed8; font-weight: 700;">~55 km (50 mins)</span>
                </li>
                <li style="display: flex; justify-content: space-between;">
                  <span><strong>Hyderabad Airport (HYD):</strong></span>
                  <span style="color: #1d4ed8; font-weight: 700;">~260 km (3.5 hrs)</span>
                </li>
              </ul>
            </div>
            
            <div style="background: #eff6ff; padding: 0.85rem; border-radius: var(--radius-sm); border: 1px solid #bfdbfe; font-size: 0.82rem; color: #1e40af; margin-top: 1rem;">
              💡 <strong>Travel Tip:</strong> Regular auto-rickshaws, private cabs, and college buses connect Nandyal town directly to the campus entrance on NH-40.
            </div>
          </div>
        </div>
      </div>

      <!-- Accommodation -->
      <div class="section-header" id="accommodation">
        <div class="section-subtitle">Stay &amp; Hospitality</div>
        <h2 class="section-title">Recommended Hotels &amp; Accommodations in Nandyal</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Recommended business and deluxe hotels in Nandyal town (~10–12 km from campus). SREC provides dedicated assistance for delegates and authors.</p>
      </div>

      <!-- Hotels Grid -->
      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 1.5rem; margin-bottom: 2.5rem;">
        {hotels_html}
      </div>

      <!-- Campus Guest House & Hostels + Transport Assistance Cards -->
      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 1.5rem; margin-bottom: 4rem;">
        <div class="card" style="border-left: 4px solid var(--secondary); background: #f8fafc;">
          <div style="display: flex; align-items: center; gap: 0.65rem; margin-bottom: 0.75rem;">
            <span style="font-size: 1.5rem;">🏛️</span>
            <h4 style="font-size: 1.15rem; font-weight: 700; color: var(--primary); margin: 0;">Campus Guest House &amp; Hostels</h4>
          </div>
          <p style="font-size: 0.88rem; color: #0f172a; font-weight: 500; line-height: 1.65; text-align: justify; text-justify: inter-word; margin-bottom: 0.75rem;">
            <strong>Santhiram Guest House:</strong> Limited furnished, air-conditioned executive guest suites on the SREC campus are reserved for invited Keynote Speakers, Session Chairs, and International Guests.
          </p>
          <p style="font-size: 0.88rem; color: #0f172a; font-weight: 500; line-height: 1.65; text-align: justify; text-justify: inter-word; margin: 0;">
            <strong>Student &amp; Scholar Hostels:</strong> Separate secure on-campus hostel accommodation (Boys &amp; Girls) with mess facilities is available at nominal rates for registered student authors and research scholars upon prior request.
          </p>
        </div>

        <div class="card" style="border-left: 4px solid var(--accent); background: #f8fafc;">
          <div style="display: flex; align-items: center; gap: 0.65rem; margin-bottom: 0.75rem;">
            <span style="font-size: 1.5rem;">🚌</span>
            <h4 style="font-size: 1.15rem; font-weight: 700; color: var(--primary); margin: 0;">Complimentary Conference Shuttle</h4>
          </div>
          <p style="font-size: 0.88rem; color: #0f172a; font-weight: 500; line-height: 1.65; text-align: justify; text-justify: inter-word; margin-bottom: 0.75rem;">
            Complimentary college bus shuttle service will be operated between central Nandyal pickup points (Railway Station, RTC Bus Stand, and partner hotels) and the Santhiram Engineering College campus in the morning and evening on conference dates (<strong>12–13 February 2028</strong>).
          </p>
          <div style="background: #ffffff; border: 1px solid var(--border); border-radius: var(--radius-sm); padding: 0.75rem; font-size: 0.82rem; color: var(--text-muted);">
            <div>📞 <strong>Accommodation Support:</strong> +91 9885424311</div>
            <div style="margin-top: 0.2rem;">✉️ <strong>Email:</strong> <a href="mailto:icadis2028@srecnandyal.edu.in" style="color: var(--secondary); font-weight: 600;">icadis2028@srecnandyal.edu.in</a></div>
          </div>
        </div>
      </div>

      <!-- Tourism -->
      <div class="section-header" id="tourism">
        <div class="section-subtitle">Local Heritage &amp; Attractions</div>
        <h2 class="section-title">Places to Visit Around Nandyal</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Explore the world-famous natural wonders, historic temples, and scenic landscapes surrounding Nandyal.</p>
      </div>

      <div class="tourism-grid">
        {tourism_html}
      </div>
    </div>
  </section>
"""
    render_page("venue-tourism.html", "Venue, Travel & Tourism", "venue", body)

build()