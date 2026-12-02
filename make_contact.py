import sys
sys.path.append(r"F:\ICADIS 2028\website")
from template import render_page

def build():
    body = """
  <div class="page-banner">
    <div class="container page-banner-content">
      <div>
        <h1>Contact Us</h1>
        <div class="breadcrumbs">
          <a href="index.html">Home</a> &gt; <span>Contact Us</span>
        </div>
      </div>
      <div style="font-size: 0.9rem; color: #fbbf24; font-weight: 600;">
        Conference Secretariat &amp; Inquiry Desk
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="section-header">
        <div class="section-subtitle">Get In Touch</div>
        <h2 class="section-title">Conference Secretariat</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Have questions regarding submissions, registration, or travel? We are here to assist you.</p>
      </div>

      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 2rem; margin-bottom: 3.5rem;">
        
        <!-- Contact Information Card -->
        <div class="card">
          <h3 style="font-size: 1.3rem; font-weight: 700; color: var(--primary); margin-bottom: 1.25rem;">
            Contact Details
          </h3>

          <div style="display: flex; flex-direction: column; gap: 1.25rem; font-size: 0.95rem; color: #0f172a; font-weight: 500;">
            <div style="display: flex; gap: 0.85rem; align-items: flex-start;">
              <div style="background: #eff6ff; color: #1d4ed8; padding: 0.6rem; border-radius: var(--radius-sm);">📍</div>
              <div>
                <strong>Conference Venue &amp; Postal Address:</strong><br>
                Department of Computer Science and Engineering<br>
                Santhiram Engineering College (Autonomous)<br>
                NH-40, Nerawada Cross Roads, Nandyal - 518501,<br>
                Andhra Pradesh, India.
              </div>
            </div>

            <div style="display: flex; gap: 0.85rem; align-items: flex-start;">
              <div style="background: #eff6ff; color: #1d4ed8; padding: 0.6rem; border-radius: var(--radius-sm);">✉️</div>
              <div>
                <strong>Official Conference Email:</strong><br>
                <a href="mailto:icadis2028@srecnandyal.edu.in">icadis2028@srecnandyal.edu.in</a><br>
                <span style="font-size: 0.85rem; color: #1e293b; font-weight: 500;">(For paper queries, registration &amp; sponsorship)</span>
              </div>
            </div>

            <div style="display: flex; gap: 0.85rem; align-items: flex-start;">
              <div style="background: #eff6ff; color: #1d4ed8; padding: 0.6rem; border-radius: var(--radius-sm);">📞</div>
              <div>
                <strong>Telephone / Helpline:</strong><br>
                +91 9885424311<br>
                <span style="font-size: 0.85rem; color: #1e293b; font-weight: 500;">(Monday to Saturday, 9:00 AM – 5:00 PM IST)</span>
              </div>
            </div>

            <div style="display: flex; gap: 0.85rem; align-items: flex-start;">
              <div style="background: #eff6ff; color: #1d4ed8; padding: 0.6rem; border-radius: var(--radius-sm);">👨‍🏫</div>
              <div>
                <strong>Conference General Chairs &amp; Coordinators:</strong><br>
                Dr. S.Md. Farooq, Professor &amp; Head, Dept of CSE<br>
                Faculty Coordinators, ICADIS 2028 Organizing Team
              </div>
            </div>
          </div>
        </div>

        <!-- Interactive Inquiry Form -->
        <div class="card">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.25rem; flex-wrap: wrap; gap: 0.5rem;">
            <h3 style="font-size: 1.3rem; font-weight: 700; color: var(--primary); margin: 0;">
              Send an Inquiry
            </h3>
            <span style="font-size: 0.8rem; background: #eff6ff; color: #1d4ed8; padding: 0.25rem 0.65rem; border-radius: var(--radius-sm); font-weight: 600; border: 1px solid #bfdbfe;">
              Direct to: icadis2028@srecnandyal.edu.in
            </span>
          </div>

          <div id="formFeedback" style="display: none; background: #ecfdf5; border: 1px solid #6ee7b7; color: #065f46; padding: 1.25rem; border-radius: var(--radius-sm); margin-bottom: 1.25rem; font-size: 0.9rem;">
          </div>

          <form id="contactForm" action="https://formsubmit.co/icadis2028@srecnandyal.edu.in" method="POST">
            <input type="hidden" name="_subject" id="formSubjectHidden" value="New ICADIS 2028 Conference Inquiry">
            <input type="hidden" name="_template" value="table">
            <input type="hidden" name="_captcha" value="false">

            <div class="form-group">
              <label class="form-label" for="contactName">Full Name *</label>
              <input type="text" id="contactName" name="name" class="form-control" required placeholder="Dr. / Prof. / Mr. / Ms. Your Name">
            </div>

            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
              <div class="form-group">
                <label class="form-label" for="contactEmail">Email Address *</label>
                <input type="email" id="contactEmail" name="email" class="form-control" required placeholder="name@institution.edu">
              </div>
              <div class="form-group">
                <label class="form-label" for="contactPhone">Phone / WhatsApp</label>
                <input type="tel" id="contactPhone" name="phone" class="form-control" placeholder="+91 98765 43210">
              </div>
            </div>

            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
              <div class="form-group">
                <label class="form-label" for="contactPaperId">Paper ID (If submitted)</label>
                <input type="text" id="contactPaperId" name="paper_id" class="form-control" placeholder="e.g. ICADIS-2028-102">
              </div>
              <div class="form-group">
                <label class="form-label" for="contactSubject">Query Subject *</label>
                <select id="contactSubject" name="category" class="form-control" required>
                  <option value="">Select Topic...</option>
                  <option value="Paper Submission & Review">Paper Submission / Review</option>
                  <option value="Registration & Fee Payment">Registration &amp; Fee Payment</option>
                  <option value="Travel & Accommodation">Travel &amp; Accommodation</option>
                  <option value="Sponsorship & Exhibition">Sponsorship &amp; Exhibition</option>
                  <option value="General Inquiry">Other Inquiry</option>
                </select>
              </div>
            </div>

            <div class="form-group">
              <label class="form-label" for="contactMessage">Message / Details *</label>
              <textarea id="contactMessage" name="message" class="form-control" rows="4" required placeholder="Please describe your query in detail..."></textarea>
            </div>

            <button type="submit" id="btnSubmitForm" class="btn btn-primary" style="width: 100%; font-size: 1rem; padding: 0.85rem 1.25rem;">
              ✉️ Send Inquiry to icadis2028@srecnandyal.edu.in &rarr;
            </button>

            <div style="margin-top: 1rem; text-align: center; font-size: 0.85rem; color: #1e293b; font-weight: 500; border-top: 1px solid #f1f5f9; padding-top: 0.75rem;">
              Or email the secretariat directly: <a href="mailto:icadis2028@srecnandyal.edu.in" style="color: #1d4ed8; font-weight: 700; text-decoration: underline;">icadis2028@srecnandyal.edu.in</a>
            </div>
          </form>
        </div>

      </div>

      <!-- Google Maps Embed -->
      <div class="card" style="padding: 1.5rem;">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem; margin-bottom: 1rem;">
          <h3 style="font-size: 1.2rem; font-weight: 700; color: var(--primary); margin: 0;">
            📍 Campus Location on Google Maps
          </h3>
          <div style="display: flex; gap: 0.75rem;">
            <a href="https://maps.google.com/?q=Santhiram+Engineering+College+Nandyal" target="_blank" rel="noopener" class="btn btn-sm btn-outline-primary">
              Open in Google Maps &rarr;
            </a>
            <a href="https://www.google.com/maps/dir//Santhiram+Engineering+College,+NH-40,+Nerawada,+Andhra+Pradesh+518501" target="_blank" rel="noopener" class="btn btn-sm btn-accent">
              Get Driving Directions &rarr;
            </a>
          </div>
        </div>
        <div style="width: 100%; height: 380px; border-radius: var(--radius-md); overflow: hidden; border: 1px solid var(--border);">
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
  </section>
"""
    render_page("contact.html", "Contact Us & Inquiry Desk", "contact", body)

build()