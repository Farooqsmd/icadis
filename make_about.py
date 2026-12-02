import sys
sys.path.append(r"F:\ICADIS 2028\website")
from template import render_page

def build():
    body = """
  <div class="page-banner">
    <div class="container page-banner-content">
      <div>
        <h1>About Us</h1>
        <div class="breadcrumbs">
          <a href="index.html">Home</a> &gt; <span>About Us</span>
        </div>
      </div>
      <div style="font-size: 0.9rem; color: #fbbf24; font-weight: 600;">
        Santhiram Engineering College (Autonomous), Nandyal
      </div>
    </div>
  </div>

  <section class="section" id="conference">
    <div class="container">
      <div class="section-header">
        <div class="section-subtitle">Conference Overview</div>
        <h2 class="section-title">About ICADIS 2028</h2>
        <div class="title-underline"></div>
      </div>

      <div class="card" style="margin-bottom: 3rem;">
        <p style="font-size: 1rem; color: #0f172a; font-weight: 500; line-height: 1.8; margin-bottom: 1.25rem; text-align: justify; text-justify: inter-word;">
          The <strong>International Conference on Advanced Computing, Data Science and Intelligent Systems (ICADIS 2028)</strong> aims to provide a dynamic international platform for researchers, academicians, industry professionals, scientists, and research scholars to present and exchange their latest research findings, innovative ideas, and technological advancements in the rapidly evolving fields of computing and intelligent technologies.
        </p>
        <p style="font-size: 1rem; color: #0f172a; font-weight: 500; line-height: 1.8; margin-bottom: 1.25rem; text-align: justify; text-justify: inter-word;">
          The conference focuses on emerging developments in Advanced Computing, Data Science, Artificial Intelligence, Machine Learning, Generative AI, Cybersecurity, Cloud Computing, Internet of Things (IoT), and multidisciplinary intelligent engineering applications. It encourages meaningful discussions, interdisciplinary collaboration, knowledge sharing, and the development of innovative solutions to real-world challenges.
        </p>
        <p style="font-size: 1rem; color: #0f172a; font-weight: 500; line-height: 1.8; text-align: justify; text-justify: inter-word;">
          ICADIS 2028 invites original, unpublished research contributions that demonstrate theoretical advancements, practical implementations, innovative methodologies, and experimental results across the conference themes. The conference will provide opportunities for participants to interact with experts, explore emerging research directions, and establish collaborations between academic institutions, research laboratories, and industry organizations globally.
        </p>
      </div>

      <!-- About SREC -->
      <div class="section-header" id="college">
        <div class="section-subtitle">Host Institution</div>
        <h2 class="section-title">About Santhiram Engineering College (Autonomous)</h2>
        <div class="title-underline"></div>
      </div>

      <div class="card" style="margin-bottom: 3rem;">
        <p style="font-size: 1rem; color: #0f172a; font-weight: 500; line-height: 1.8; margin-bottom: 1.25rem; text-align: justify; text-justify: inter-word;">
          <strong>Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh</strong>, is a premier institution committed to excellence in technical education, research, innovation, and holistic student development. The institution strives to nurture competent engineering professionals with strong technical knowledge, professional ethics, leadership qualities, and a commitment to societal development.
        </p>
        <p style="font-size: 1rem; color: #0f172a; font-weight: 500; line-height: 1.8; margin-bottom: 1.25rem; text-align: justify; text-justify: inter-word;">
          The college provides a conducive academic environment supported by experienced faculty, modern infrastructure, well-equipped laboratories, advanced computing facilities, and innovative teaching-learning practices. With a focus on outcome-based education, the institution continuously works towards enhancing the academic and professional competencies of students to meet the evolving requirements of industry and emerging technologies.
        </p>
        <p style="font-size: 1rem; color: #0f172a; font-weight: 500; line-height: 1.8; margin-bottom: 1.25rem; text-align: justify; text-justify: inter-word;">
          Santhiram Engineering College emphasizes the integration of academic learning with practical exposure through industry interactions, internships, technical workshops, faculty development programmes, certification courses, research activities, and collaborative initiatives. The institution encourages students to explore emerging domains such as Artificial Intelligence, Machine Learning, Data Science, Cybersecurity, Internet of Things, Cloud Computing, and other advanced technological areas.
        </p>
        <p style="font-size: 1rem; color: #0f172a; font-weight: 500; line-height: 1.8; text-align: justify; text-justify: inter-word;">
          Through its commitment to quality education, industry engagement, research excellence, and continuous improvement, Santhiram Engineering College aspires to prepare graduates who can contribute meaningfully to technological advancement and sustainable societal development.
        </p>
      </div>

      <!-- About CSE Dept -->
      <div class="section-header" id="department">
        <div class="section-subtitle">Organizing Department</div>
        <h2 class="section-title">Department of Computer Science and Engineering</h2>
        <div class="title-underline"></div>
      </div>

      <div class="card">
        <p style="font-size: 1rem; color: #0f172a; font-weight: 500; line-height: 1.8; margin-bottom: 1.25rem; text-align: justify; text-justify: inter-word;">
          The <strong>Department of Computer Science and Engineering (CSE)</strong> at Santhiram Engineering College (Autonomous), established in 2007, is committed to providing quality technical education, promoting research and innovation, and developing competent engineering professionals equipped to meet the evolving demands of the IT industry and society.
        </p>
        <p style="font-size: 1rem; color: #0f172a; font-weight: 500; line-height: 1.8; margin-bottom: 1.25rem; text-align: justify; text-justify: inter-word;">
          Since its inception with an initial intake of 60 students, the department has progressively expanded its academic programmes and infrastructure to accommodate the growing demand for computer science education. With an intake of <strong>300 undergraduate students</strong>, the department also offers postgraduate programmes in <strong>M.Tech Computer Science and Engineering</strong> and <strong>M.Tech Artificial Intelligence and Machine Learning</strong>, introduced in 2024.
        </p>
        <p style="font-size: 1rem; color: #0f172a; font-weight: 500; line-height: 1.8; margin-bottom: 1.25rem; text-align: justify; text-justify: inter-word;">
          The department is supported by a team of <strong>26 dedicated and qualified faculty members</strong> who strive to create an effective teaching-learning environment through innovative pedagogical practices, experiential learning, research activities, and industry-oriented training. The department is <strong>NBA accredited</strong> and emphasizes outcome-based education, continuous assessment, professional development, and student-centered learning.
        </p>
        
        <div style="background: #f8fafc; border-left: 4px solid #1d4ed8; padding: 1.5rem; border-radius: var(--radius-sm); margin: 1.5rem 0;">
          <h4 style="font-size: 1.1rem; font-weight: 700; color: #0f2b48; margin-bottom: 0.75rem;">Department Highlights &amp; Specialized Infrastructure:</h4>
          <ul style="font-size: 0.95rem; color: #0f172a; font-weight: 500; line-height: 1.8;">
            <li>💻 <strong>Computing Infrastructure:</strong> Approximately 400 networked computers with high-speed internet, smart classrooms with interactive boards and projectors, and campus-wide Wi-Fi.</li>
            <li>🤖 <strong>Industry-Sponsored Centers of Excellence:</strong> NVIDIA-sponsored Embedded AI Lab and Texas Instruments Lab for real-world projects and edge intelligence.</li>
            <li>🤝 <strong>Industry MoUs &amp; Partners:</strong> Active collaborations with AWS Academy, EduSkills Foundation, Brain O Vision, Indian Servers, AIMERS, Reshapp, Savory Minds, and Excel R.</li>
            <li>🏆 <strong>Professional Chapters:</strong> Dynamic student chapters of IEEE, ISTE, and CSI organizing hackathons, codeathons, and technical symposiums.</li>
          </ul>
        </div>

        
      <!-- Campus & Infrastructure Gallery -->
      <div class="section-header" style="margin-top: 4.5rem;">
        <div class="section-subtitle">Visual Tour</div>
        <h2 class="section-title">Campus &amp; Infrastructure Showcase</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Experience the vibrant, modern, green academic environment at Santhiram Engineering College (Autonomous), Nandyal.</p>
      </div>

      <div class="gallery-grid">
        <div class="gallery-card">
          <div class="gallery-img-wrap">
            <span class="gallery-badge">Main Entrance</span>
            <img src="assets/campus-entrance.jpg" alt="SREC Main Entrance Gate" class="gallery-img">
          </div>
          <div class="gallery-caption">
            <h4>Grand Campus Entrance</h4>
            <p>Architectural gateway situated directly on National Highway 40, connecting the campus with Kurnool and Kadapa.</p>
          </div>
        </div>

        <div class="gallery-card">
          <div class="gallery-img-wrap">
            <span class="gallery-badge">Academic Block</span>
            <img src="assets/campus-block.jpg" alt="SREC Academic Block" class="gallery-img">
          </div>
          <div class="gallery-caption">
            <h4>Main Academic Complex</h4>
            <p>Spacious multi-storeyed academic wings featuring traditional dome architecture, surrounded by manicured lawns and palm trees.</p>
          </div>
        </div>

        <div class="gallery-card">
          <div class="gallery-img-wrap">
            <span class="gallery-badge">Campus Avenue</span>
            <img src="assets/campus-walkway.jpg" alt="Central Campus Avenue" class="gallery-img">
          </div>
          <div class="gallery-caption">
            <h4>Central Walkway &amp; Gardens</h4>
            <p>Lush green pathways connecting lecture halls, laboratories, library, and conference auditoriums.</p>
          </div>
        </div>

        <div class="gallery-card">
          <div class="gallery-img-wrap">
            <span class="gallery-badge">Scenic Panorama</span>
            <img src="assets/campus-panorama.jpg" alt="Campus Panoramic View" class="gallery-img">
          </div>
          <div class="gallery-caption">
            <h4>Panoramic Campus Landscape</h4>
            <p>Elevated scenic perspective of the academic blocks against the backdrop of the Nallamala / Eastern Ghats foothills.</p>
          </div>
        </div>
      </div>

<div style="text-align: center; margin-top: 2.5rem; padding: 2rem; background: #f8fafc; border-radius: var(--radius-md); border: 1px solid var(--border);">
          <h3 style="font-size: 1.25rem; font-weight: 700; color: var(--primary); margin-bottom: 0.5rem;">Conference Leadership &amp; Advisory Boards</h3>
          <p style="font-size: 0.95rem; color: #1e293b; font-weight: 500; margin-bottom: 1.25rem; text-align: center;">Meet the eminent academicians, administrators, and technical program chairs steering ICADIS 2028.</p>
          <a href="committee.html" class="btn btn-primary">View Conference &amp; Organizing Committees &rarr;</a>
        </div>
      </div>
    </div>
  </section>
"""
    render_page("about.html", "About Us & Host Institution", "about", body)

build()