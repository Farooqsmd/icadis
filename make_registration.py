import sys
sys.path.append(r"F:\ICADIS 2028\website")
from template import render_page
from data import DATES, FEES_SCHEDULE

def build():
    # Dates table rows
    date_rows = []
    for title, dt, hl, desc in DATES:
        st = '<span class="badge-tag badge-edition">Deadlines</span>' if hl else '<span class="badge-tag badge-accreditation">Milestone</span>'
        row_hl = 'style="background: #fffbeb;"' if hl else ""
        date_rows.append(f"""
        <tr {row_hl}>
          <td style="font-weight: 700; color: var(--primary);">{title}</td>
          <td style="font-weight: 800; color: #1d4ed8;">{dt}</td>
          <td style="color: var(--text-muted);">{desc}</td>
          <td>{st}</td>
        </tr>
        """)
    date_table_rows = "\n".join(date_rows)

    # Unified Fee Table rows
    fee_rows = []
    for item in FEES_SCHEDULE:
        if item["is_foreign"]:
            row_style = 'style="background: #f0fdf4; border-left: 4px solid #10b981;"'
            cat_html = f"""<div>
              <div style="display: flex; align-items: center; gap: 0.5rem; flex-wrap: wrap;">
                <strong style="color: var(--primary); font-size: 0.98rem;">{item['category']}</strong>
                <span style="background: #0284c7; color: #ffffff; font-size: 0.72rem; font-weight: 700; padding: 0.2rem 0.55rem; border-radius: 9999px;">
                  USD ($)
                </span>
              </div>
              <div style="font-size: 0.8rem; color: #0369a1; font-weight: 600; margin-top: 0.25rem;">
                🌐 Flat rate applicable to all International Authors across Students, Academicians &amp; Industry delegates
              </div>
            </div>"""
        else:
            row_style = ""
            cat_html = f"""<div>
              <div style="display: flex; align-items: center; gap: 0.5rem; flex-wrap: wrap;">
                <strong style="color: var(--primary); font-size: 0.98rem;">{item['category']}</strong>
                <span style="background: #f1f5f9; color: #0f172a; font-size: 0.72rem; font-weight: 700; padding: 0.2rem 0.55rem; border-radius: 9999px; border: 1px solid #cbd5e1;">
                  INR (₹)
                </span>
              </div>
              <div style="font-size: 0.78rem; color: #1e293b; font-weight: 500; margin-top: 0.2rem;">
                🇮🇳 Indian Authors &amp; Delegates
              </div>
            </div>"""

        fee_rows.append(f"""
        <tr {row_style}>
          <td style="padding: 1.15rem 1rem;">
            {cat_html}
          </td>
          <td class="fee-badge" style="font-weight: 800; color: #1d4ed8; font-size: 1.05rem;">
            {item['ieee_cs']}
          </td>
          <td class="fee-badge" style="font-weight: 800; color: #0284c7; font-size: 1.05rem;">
            {item['ieee']}
          </td>
          <td class="fee-badge" style="font-weight: 800; color: #b45309; font-size: 1.05rem;">
            {item['non_ieee']}
          </td>
        </tr>
        """)
    fee_table_rows = "\n".join(fee_rows)

    body = f"""
  <div class="page-banner">
    <div class="container page-banner-content">
      <div>
        <h1>Important Dates &amp; Registration</h1>
        <div class="breadcrumbs">
          <a href="index.html">Home</a> &gt; <span>Registration</span>
        </div>
      </div>
      <div style="font-size: 0.9rem; color: #fbbf24; font-weight: 600;">
        Early Registration Deadline: 20 December 2027
      </div>
    </div>
  </div>

  <section class="section" id="dates">
    <div class="container">
      <div class="section-header">
        <div class="section-subtitle">Timeline</div>
        <h2 class="section-title">Important Dates Schedule</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Key deadlines for paper submission, peer-review notification, registration, and conference days.</p>
      </div>

      <div class="table-container" style="box-shadow: var(--shadow-sm); border-radius: var(--radius-lg); overflow: hidden; border: 1px solid var(--border); margin-bottom: 2rem;">
        <table class="custom-table" style="margin: 0;">
          <thead style="background: #091a2c;">
            <tr>
              <th style="background: #091a2c !important; color: #ffffff !important; font-weight: 700; padding: 1.1rem 1.25rem;">Event / Milestone</th>
              <th style="background: #091a2c !important; color: #ffffff !important; font-weight: 700; padding: 1.1rem 1.25rem;">Date</th>
              <th style="background: #091a2c !important; color: #ffffff !important; font-weight: 700; padding: 1.1rem 1.25rem;">Description</th>
              <th style="background: #091a2c !important; color: #ffffff !important; font-weight: 700; padding: 1.1rem 1.25rem;">Status</th>
            </tr>
          </thead>
          <tbody>
            {date_table_rows}
          </tbody>
        </table>
      </div>

      <!-- Registration Fee Structure -->
      <div class="section-header" id="fee" style="margin-top: 4.5rem;">
        <div class="section-subtitle">Conference Pricing</div>
        <h2 class="section-title">Registration Fee Structure</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Unified registration fee schedule for Indian Authors (INR ₹) and Foreign Authors (USD $).</p>
      </div>

      <!-- Unified Fee Table -->
      <div class="table-container" style="box-shadow: var(--shadow-sm); border-radius: var(--radius-lg); overflow: hidden; border: 1px solid var(--border); margin-bottom: 2rem;">
        <table class="custom-table" style="margin: 0;">
          <thead style="background: #091a2c;">
            <tr>
              <th style="background: #091a2c !important; color: #ffffff !important; font-weight: 700; padding: 1.1rem 1.25rem;">Registration Category</th>
              <th style="background: #091a2c !important; color: #ffffff !important; font-weight: 700; padding: 1.1rem 1.25rem;">IEEE CS Member</th>
              <th style="background: #091a2c !important; color: #ffffff !important; font-weight: 700; padding: 1.1rem 1.25rem;">IEEE Member</th>
              <th style="background: #091a2c !important; color: #ffffff !important; font-weight: 700; padding: 1.1rem 1.25rem;">Non-IEEE Member</th>
            </tr>
          </thead>
          <tbody>
            {fee_table_rows}
          </tbody>
        </table>
      </div>

      <div class="notice-box">
        <svg width="22" height="22" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd"/></svg>
        <div>
          <strong>Registration Inclusions &amp; Page Charges:</strong> The registration fee includes admission to all technical sessions, keynote lectures, conference kit, proceedings, lunch, and refreshments on both conference days. Standard paper length is 6 pages. Additional pages up to 2 extra pages are charged at <strong>₹1,000 per page</strong> (Indian) or <strong>$25 per page</strong> (Foreign).
        </div>
      </div>

      <!-- Payment Section -->
      <div class="section-header" id="payment" style="margin-top: 4.5rem;">
        <div class="section-subtitle">Remittance</div>
        <h2 class="section-title">Registration Payment Details</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Remit the applicable registration fee via Wire Transfer / NEFT / RTGS or UPI and save the transaction receipt.</p>
      </div>

      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 2rem;">
        <!-- Bank Details Card -->
        <div class="card">
          <div class="card-title">
            <svg width="22" height="22" fill="#1d4ed8" viewBox="0 0 20 20"><path d="M4 4a2 2 0 00-2 2v1h16V6a2 2 0 00-2-2H4z"/><path fill-rule="evenodd" d="M18 9H2v5a2 2 0 002 2h12a2 2 0 002-2V9zM4 13a1 1 0 011-1h1a1 1 0 110 2H5a1 1 0 01-1-1zm5-1a1 1 0 100 2h1a1 1 0 100-2H9z" clip-rule="evenodd"/></svg>
            Bank Wire Transfer (NEFT / RTGS / IMPS)
          </div>
          <div class="copy-card">
            <div class="copy-row">
              <span class="copy-label">Account Name:</span>
              <span class="copy-value">SANTHIRAM ENGINEERING COLLEGE - ICADIS</span>
            </div>
            <div class="copy-row">
              <span class="copy-label">Account Number:</span>
              <span class="copy-value">
                <span>3879201004567</span>
                <button class="btn-copy" onclick="copyText('3879201004567', this)">Copy</button>
              </span>
            </div>
            <div class="copy-row">
              <span class="copy-label">Bank Name:</span>
              <span class="copy-value">State Bank of India (SBI)</span>
            </div>
            <div class="copy-row">
              <span class="copy-label">Branch:</span>
              <span class="copy-value">Nandyal Main Branch</span>
            </div>
            <div class="copy-row">
              <span class="copy-label">IFSC Code:</span>
              <span class="copy-value">
                <span>SBIN0000881</span>
                <button class="btn-copy" onclick="copyText('SBIN0000881', this)">Copy</button>
              </span>
            </div>
            <div class="copy-row">
              <span class="copy-label">SWIFT Code (Foreign Wire):</span>
              <span class="copy-value">
                <span>SBININBB881</span>
                <button class="btn-copy" onclick="copyText('SBININBB881', this)">Copy</button>
              </span>
            </div>
            <div class="copy-row">
              <span class="copy-label">MICR Code:</span>
              <span class="copy-value">518002102</span>
            </div>
          </div>
        </div>

        <!-- UPI / QR Card -->
        <div class="card">
          <div class="card-title">
            <svg width="22" height="22" fill="#d97706" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M3 4a1 1 0 011-1h3a1 1 0 011 1v3a1 1 0 01-1 1H4a1 1 0 01-1-1V4zm2 2V5h1v1H5zM3 13a1 1 0 011-1h3a1 1 0 011 1v3a1 1 0 01-1 1H4a1 1 0 01-1-1v-3zm2 2v-1h1v1H5zM13 3a1 1 0 00-1 1v3a1 1 0 001 1h3a1 1 0 001-1V4a1 1 0 00-1-1h-3zm1 2v1h1V5h-1z" clip-rule="evenodd"/></svg>
            UPI &amp; Digital Payments (India)
          </div>
          <div class="copy-card" style="text-align: center;">
            <div style="margin-bottom: 0.75rem;">
              <span class="copy-label">Conference UPI ID:</span>
              <div class="copy-value" style="justify-content: center; margin-top: 0.25rem;">
                <span>srec.icadis2028@sbi</span>
                <button class="btn-copy" onclick="copyText('srec.icadis2028@sbi', this)">Copy</button>
              </div>
            </div>
            <div style="background: #ffffff; border: 2px dashed #cbd5e1; border-radius: var(--radius-md); padding: 1.5rem; display: inline-block; margin-top: 0.5rem;">
              <div style="font-size: 2.5rem; margin-bottom: 0.25rem;">📱</div>
              <div style="font-weight: 700; color: var(--primary); font-size: 0.95rem;">Scan to Pay via UPI</div>
              <div style="font-size: 0.78rem; color: var(--text-muted);">GPay, PhonePe, Paytm, BHIM</div>
            </div>
          </div>
        </div>
      </div>

      <!-- Copyright & Registration Guidelines -->
      <div class="card" id="copyright" style="margin-top: 3rem;">
        <div class="card-title">
          <svg width="22" height="22" fill="#0369a1" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 2a1 1 0 00-1 1v1a1 1 0 002 0V3a1 1 0 00-1-1zM4 4h3a3 3 0 006 0h3a2 2 0 012 2v9a2 2 0 01-2 2H4a2 2 0 01-2-2V6a2 2 0 012-2zm2 5a1 1 0 011-1h6a1 1 0 110 2H7a1 1 0 01-1-1zm1 3a1 1 0 100 2h6a1 1 0 100-2H7z" clip-rule="evenodd"/></svg>
          Registration Guidelines &amp; E-Copyright Submission
        </div>
        <ol style="display: flex; flex-direction: column; gap: 0.75rem; font-size: 0.92rem; color: #0f172a; font-weight: 500; line-height: 1.6; padding-left: 1.25rem; list-style: decimal;">
          <li>Complete the registration payment through Net Banking, NEFT/RTGS, or UPI.</li>
          <li>Save the transaction reference number (UTR) and take a high-resolution screenshot/receipt of the payment.</li>
          <li>Fill in the ICADIS 2028 Online Author Registration Form with your Paper ID, Author details, and payment proof.</li>
          <li>Download and sign the conference E-Copyright Form, then upload the scanned PDF alongside the camera-ready manuscript on the Microsoft CMT portal.</li>
          <li>A formal registration confirmation receipt will be issued to the corresponding author via email within 3 business days.</li>
        </ol>
      </div>

      <!-- Travel & Accommodation Help Banner -->
      <div class="card" style="margin-top: 2rem; background: linear-gradient(135deg, #eff6ff 0%, #f0fdf4 100%); border: 1px solid #bfdbfe; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 1.25rem;">
        <div style="flex: 1; min-width: 280px;">
          <h4 style="font-size: 1.15rem; font-weight: 700; color: var(--primary); margin: 0 0 0.35rem 0;">
            🏨 Planning Your Stay in Nandyal?
          </h4>
          <p style="font-size: 0.88rem; color: #0f172a; font-weight: 500; margin: 0; line-height: 1.5; text-align: justify; text-justify: inter-word;">
            Explore our curated list of 5 recommended hotels in Nandyal (Hotel DR Indraaprasthaa, Hotel Suraj Grand, Hotel Pallas Pride, Tejaswi Hotel, and B9 Grand Hotel), on-campus guest facilities, and complimentary conference shuttle details.
          </p>
        </div>
        <div>
          <a href="venue-tourism.html#accommodation" class="btn btn-sm btn-primary" style="white-space: nowrap;">
            View Accommodations in Nandyal &rarr;
          </a>
        </div>
      </div>
    </div>
  </section>
"""
    render_page("dates-registration.html", "Important Dates & Registration", "registration", body)

build()