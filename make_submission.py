import sys
sys.path.append(r"F:\ICADIS 2028\website")
from template import render_page

def build():
    body = """
  <div class="page-banner">
    <div class="container page-banner-content">
      <div>
        <h1>Paper Submission &amp; Author Guidelines</h1>
        <div class="breadcrumbs">
          <a href="index.html">Home</a> &gt; <span>Paper Submission</span>
        </div>
      </div>
      <div style="font-size: 0.9rem; color: #fbbf24; font-weight: 600;">
        Full Paper Deadline: 30 September 2027
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="section-header">
        <div class="section-subtitle">Author Instructions</div>
        <h2 class="section-title">Submission &amp; Camera-Ready Guidelines</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Please carefully review the policies and formatting standards before preparing your manuscript.</p>
      </div>

      <!-- CMT Portal Card -->
      <div class="card card-dark" style="background: linear-gradient(135deg, #091a2c, #134074); color: #ffffff; margin-bottom: 2.5rem; padding: 2.5rem;">
        <div style="display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 2rem; align-items: center;">
          <div>
            <div style="display: inline-block; background: #fbbf24; color: #0f2b48; font-weight: 800; font-size: 0.75rem; padding: 0.25rem 0.65rem; border-radius: var(--radius-sm); text-transform: uppercase; margin-bottom: 0.75rem;">
              Online Submission Portal
            </div>
            <h3 style="font-size: 1.7rem; font-weight: 800; color: #ffffff; margin-bottom: 0.75rem;">
              Microsoft Conference Management Toolkit (CMT)
            </h3>
            <p style="color: #f1f5f9 !important; font-size: 0.95rem; line-height: 1.6; margin-bottom: 1.25rem;">
              The peer-review process for ICADIS 2028 is managed via Microsoft CMT. Authors can submit manuscripts, track real-time review progress, and upload revised camera-ready versions through the portal.
            </p>
            <div style="display: flex; gap: 1rem; flex-wrap: wrap;">
              <a href="https://cmt3.research.microsoft.com/" target="_blank" rel="noopener noreferrer" class="btn btn-accent btn-lg" style="background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%) !important; color: #091a2c !important; font-weight: 800; border: none; box-shadow: 0 4px 14px rgba(217, 119, 6, 0.45); text-decoration: none;">
                🚀 Go to Microsoft CMT Submission Portal &rarr;
              </a>
            </div>
          </div>
          <div style="background: rgba(255, 255, 255, 0.08); border: 1px solid rgba(255, 255, 255, 0.2); padding: 1.75rem; border-radius: var(--radius-md);">
            <h4 style="color: #fbbf24; font-size: 1.1rem; font-weight: 700; margin-bottom: 0.75rem;">Official Manuscript Templates</h4>
            <p style="font-size: 0.88rem; color: #f1f5f9 !important; margin-bottom: 1.25rem; line-height: 1.5;">
              Submissions must strictly adhere to the IEEE two-column conference formatting guidelines:
            </p>
            <div style="display: flex; flex-direction: column; gap: 0.75rem;">
              <a href="assets/IEEE conference-template.docx" download class="btn btn-sm btn-outline-white" style="justify-content: flex-start; background: rgba(255, 255, 255, 0.15) !important; color: #ffffff !important; border: 1.5px solid rgba(255, 255, 255, 0.45) !important; text-decoration: none; font-weight: 600; padding: 0.65rem 1rem;">
                📄 Download IEEE Word Template (.docx)
              </a>
              <a href="assets/IEEE Conference-LaTeX-template.zip" download class="btn btn-sm btn-outline-white" style="justify-content: flex-start; background: rgba(255, 255, 255, 0.15) !important; color: #ffffff !important; border: 1.5px solid rgba(255, 255, 255, 0.45) !important; text-decoration: none; font-weight: 600; padding: 0.65rem 1rem;">
                📦 Download IEEE LaTeX Template (.zip)
              </a>
            </div>
          </div>
        </div>
      </div>

      <!-- Guidelines Grid -->
      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 2rem; margin-bottom: 3rem;">
        
        <!-- Plagiarism & Policy -->
        <div class="card">
          <div class="card-title">
            <svg width="22" height="22" fill="#ef4444" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7 4a1 1 0 11-2 0 1 1 0 012 0zm-1-9a1 1 0 00-1 1v4a1 1 0 102 0V6a1 1 0 00-1-1z" clip-rule="evenodd"/></svg>
            Similarity &amp; Plagiarism Policy
          </div>
          <ul style="display: flex; flex-direction: column; gap: 0.75rem; font-size: 0.9rem; color: #0f172a; font-weight: 500; line-height: 1.6;">
            <li><strong style="color: #b91c1c;">Similarity Threshold:</strong> The final camera-ready paper must maintain an overall similarity index of <strong>less than 20%</strong>.</li>
            <li><strong style="color: #b91c1c;">Single Source Limit:</strong> Similarity from any individual source must <strong>not exceed 3%</strong>.</li>
            <li><strong>Plagiarism Check:</strong> Authors are strictly responsible for pre-screening submissions via Turnitin / iThenticate. Submissions violating these thresholds will be rejected.</li>
          </ul>
        </div>

        <!-- Paper Length -->
        <div class="card">
          <div class="card-title">
            <svg width="22" height="22" fill="#1d4ed8" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M4 4a2 2 0 012-2h4.586A2 2 0 0112 2.586L15.414 6A2 2 0 0116 7.414V16a2 2 0 01-2 2H6a2 2 0 01-2-2V4zm2 6a1 1 0 011-1h6a1 1 0 110 2H7a1 1 0 01-1-1zm1 3a1 1 0 100 2h6a1 1 0 100-2H7z" clip-rule="evenodd"/></svg>
            Paper Length &amp; Formatting
          </div>
          <ul style="display: flex; flex-direction: column; gap: 0.75rem; font-size: 0.9rem; color: #0f172a; font-weight: 500; line-height: 1.6;">
            <li><strong>Page Limit:</strong> The standard final camera-ready paper must not exceed <strong>6 pages</strong> in the prescribed IEEE format.</li>
            <li><strong>Additional Pages:</strong> Authors may include up to <strong>2 additional pages</strong> (maximum 8 pages total including references), subject to additional page charges.</li>
            <li><strong>File Format:</strong> All manuscripts must be submitted in <strong>PDF format</strong>. Completed copyright form and registration proof must accompany final submission.</li>
          </ul>
        </div>

        <!-- Authorship & Registration -->
        <div class="card">
          <div class="card-title">
            <svg width="22" height="22" fill="#d97706" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 9a3 3 0 100-6 3 3 0 000 6zm-7 9a7 7 0 1114 0H3z" clip-rule="evenodd"/></svg>
            Authorship &amp; Registration Policy
          </div>
          <ul style="display: flex; flex-direction: column; gap: 0.75rem; font-size: 0.9rem; color: #0f172a; font-weight: 500; line-height: 1.6;">
            <li><strong>Mandatory Registration:</strong> At least one author of every accepted paper must register under the <strong>Author Registration</strong> category and present the paper at ICADIS 2028.</li>
            <li><strong>Co-Author Attendance:</strong> If more than one author wishes to attend, each attending author must register separately.</li>
            <li><strong>Author List Lock:</strong> No additional authors beyond those listed in the manuscript originally submitted for review will be permitted in the camera-ready version.</li>
          </ul>
        </div>
      </div>

      <!-- Presentation Guidelines Section -->
      <div class="section-header" style="margin-top: 3.5rem;">
        <div class="section-subtitle">Presentation Standards</div>
        <h2 class="section-title">Paper Presentation Guidelines</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Authors of accepted papers are required to present their research work during the technical sessions of ICADIS 2028.</p>
      </div>

      <div class="card" style="margin-bottom: 2rem;">
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1.5rem; margin-bottom: 2rem;">
          <div style="background: #eff6ff; padding: 1.5rem; border-radius: var(--radius-md); text-align: center; border: 1px solid #bfdbfe;">
            <div style="font-size: 0.85rem; color: #1e40af; font-weight: 700; text-transform: uppercase;">Oral Presentation</div>
            <div style="font-size: 2.2rem; font-weight: 800; color: #1d4ed8; margin: 0.35rem 0;">10 Mins</div>
            <div style="font-size: 0.85rem; color: #0f172a; font-weight: 500;">Concise presentation of objectives, methodology &amp; results</div>
          </div>
          <div style="background: #fef3c7; padding: 1.5rem; border-radius: var(--radius-md); text-align: center; border: 1px solid #fde68a;">
            <div style="font-size: 0.85rem; color: #b45309; font-weight: 700; text-transform: uppercase;">Q&amp;A Session</div>
            <div style="font-size: 2.2rem; font-weight: 800; color: #d97706; margin: 0.35rem 0;">2 Mins</div>
            <div style="font-size: 0.85rem; color: #0f172a; font-weight: 500;">Discussion with session chairs and peer audience</div>
          </div>
          <div style="background: #ecfdf5; padding: 1.5rem; border-radius: var(--radius-md); text-align: center; border: 1px solid #a7f3d0;">
            <div style="font-size: 0.85rem; color: #047857; font-weight: 700; text-transform: uppercase;">Slide Limit</div>
            <div style="font-size: 2.2rem; font-weight: 800; color: #059669; margin: 0.35rem 0;">Max 8</div>
            <div style="font-size: 0.85rem; color: #0f172a; font-weight: 500;">Content slides (excluding Title and Thank You slides)</div>
          </div>
        </div>

        <h4 style="font-size: 1.15rem; font-weight: 700; color: var(--primary); margin-bottom: 1rem;">Recommended Presentation Slide Structure:</h4>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1rem; font-size: 0.92rem; color: #0f172a; font-weight: 500;">
          <div style="background: #f8fafc; padding: 1rem; border-radius: var(--radius-sm); border-left: 3px solid #1d4ed8;">
            <strong>1. Title Slide:</strong> Paper Title, Author Names, Affiliations, and Paper ID.
          </div>
          <div style="background: #f8fafc; padding: 1rem; border-radius: var(--radius-sm); border-left: 3px solid #1d4ed8;">
            <strong>2. Introduction &amp; Objectives:</strong> Research problem, background, and motivation.
          </div>
          <div style="background: #f8fafc; padding: 1rem; border-radius: var(--radius-sm); border-left: 3px solid #1d4ed8;">
            <strong>3. Related Work:</strong> Existing literature and clear identification of research gaps.
          </div>
          <div style="background: #f8fafc; padding: 1rem; border-radius: var(--radius-sm); border-left: 3px solid #1d4ed8;">
            <strong>4. Proposed Methodology:</strong> Architecture, algorithms, formulations, or frameworks.
          </div>
          <div style="background: #f8fafc; padding: 1rem; border-radius: var(--radius-sm); border-left: 3px solid #1d4ed8;">
            <strong>5. Implementation Setup:</strong> Experimental design, benchmark datasets, and tools.
          </div>
          <div style="background: #f8fafc; padding: 1rem; border-radius: var(--radius-sm); border-left: 3px solid #1d4ed8;">
            <strong>6. Results &amp; Discussion:</strong> Observations, metrics, comparisons, and novelty.
          </div>
          <div style="background: #f8fafc; padding: 1rem; border-radius: var(--radius-sm); border-left: 3px solid #1d4ed8;">
            <strong>7. Conclusion &amp; Future Scope:</strong> Contributions summary and upcoming roadmap.
          </div>
          <div style="background: #f8fafc; padding: 1rem; border-radius: var(--radius-sm); border-left: 3px solid #1d4ed8;">
            <strong>8. References:</strong> Key literature references and acknowledgments.
          </div>
        </div>
      </div>
    </div>
  </section>
"""
    render_page("submission.html", "Paper Submission & Author Guidelines", "submission", body)

build()