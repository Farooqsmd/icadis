import html
import sys
sys.path.append(r"F:\ICADIS 2028\website")
from template import render_page


COMMITTEES = [
    {
        "id": "chief-patron",
        "title": "Chief Patron",
        "members": [
            ("Chief Patron", "Dr. M. Santhiramudu", "Chairman, Santhiram Group of Institutions, Nandyal, Andhra Pradesh, India"),
        ],
    },
    {
        "id": "patrons",
        "title": "Patrons",
        "members": [
            ("Patron", "Er. M. Sivaram", "Managing Director, Santhiram Group of Institutions, Nandyal, Andhra Pradesh, India"),
            ("Patron (Honorary)", "Dr. Merugu Lakshminarayana", "Conference Chair, IEEE-Hyderabad Section, Hyderabad, India"),
        ],
    },
    {
        "id": "general-chairs",
        "title": "General Chairs",
        "members": [
            ("General Chair", "Dr. M. Venkata Subramanyam", "Professor, Department of ECE, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("General Chair", "M.G.P.L Narayana", "Chair, IEEE-Hyderabad Section, Hyderabad, India"),
        ],
    },
    {
        "id": "general-co-chairs",
        "title": "General Co-Chairs",
        "members": [
            ("General Co-Chair", "Dr. S. Md. Farooq", "Professor, Department of CSE, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("General Co-Chair", "Dr. C. Harinatha Reddy", "Chair, IEEE-Anantapur Subsection, Anantapur, India"),
            ("General Co-Chair", "Dr. E. Suresh Babu", "Associate Professor, Department of CSE, NIT Warangal, India"),
        ],
    },
    {
        "id": "steering",
        "title": "Steering Committee",
        "note": "IEEE Hyderabad Section to nominate steering committee members.",
        "members": [
            ("Steering Committee", "Dr. Y. Mallikarjuna Rao", "Professor, Department of ECE, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("Steering Committee", "Dr. N. Ramadevi", "Associate Professor, Department of CSE(DS), Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("Steering Committee", "Ts Dr. Warusia Yassin", "Associate Professor, Faculty of Artificial Intelligence and Cyber Security, Universiti Teknikal Malaysia Melaka, Malaysia"),
            ("Steering Committee", "Dr. Abhisek Srivatstava", "Associate Professor, Department of CSE, IIT Indore, India"),
            ("Steering Committee", "Prof. Xiao-Zhi Gao", "Professor, School of Computing, University of Eastern Finland, Finland"),
        ],
    },
    {
        "id": "tpc-chairs",
        "title": "Technical Program Committee Chairs",
        "members": [
            ("TPC Chair", "Mr. Mohan Raidu", "Chair, IEEE CS Chapter, IEEE Hyderabad Section, Hyderabad, India"),
            ("TPC Chair", "Mr. Mahesh Neerati", "Secretary, IEEE CS Chapter, IEEE Hyderabad Section, Hyderabad, India"),
            ("TPC Chair", "Mr. P.V.S. Maruthi Rao", "Chair, IEEE CIS Chapter, IEEE Hyderabad Section, Hyderabad, India"),
            ("TPC Chair", "Prof. V. Lakshmi Chaitanya", "Department of CSE, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("TPC Chair", "Dr. V. Raghava Mutharaju", "Associate Professor, Department of Data Science, IIT Palakkad, India"),
            ("TPC Chair", "Dr. Chandrashekar Jatoth", "Associate Professor, Department of Information Technology, NIT Raipur, India"),
            ("TPC Chair", "Dr. V. Madhu Viswanatham", "Professor, Department of SCOPE, VIT Vellore, India"),
            ("TPC Chair", "Dr. Jinan Fiaidhi", "Full Professor of Computer Science, Lakehead University, Canada"),
        ],
    },
    {
        "id": "track-chairs",
        "title": "Track Chairs",
        "members": [
            ("Track Chair", "Dr. C. Nagaraju", "Professor, Department of CSE, Yogi Vemana University, Y.S.R Kadapa, India"),
            ("Track Chair", "Dr. B. V. Ram Naresh Yadav", "Professor, Department of CSE, JNTUH UCEW, Wanaparthy, India"),
            ("Track Chair", "Dr. A.P. Siva Kumar", "Professor, Department of CSE, JNTUACEA, Ananthapuramu, India"),
            ("Track Chair", "Dr. U.S.N. Raju", "Associate Professor, Department of CSE, NIT Warangal, India"),
            ("Track Chair", "Dr. K. Sathya Babu", "Professor, Department of CSE, IIITDM Kurnool, India"),
        ],
    },
    {
        "id": "tpc",
        "title": "Technical Program Committee",
        "note": "IEEE Hyderabad Section to nominate Technical Program Committee members.",
        "members": [
            ("TPC Member", "Dr. J. Somasekar", "Professor, Department of CSE(AI-Driven DevOps), JAIN University, Bangalore, India"),
            ("TPC Member", "Dr. O. Bhaskaru", "Associate Professor, Department of Information Technology, Vignan University, Guntur, India"),
            ("TPC Member", "Dr. Sreejyothsna Ankam", "Associate Professor, Department of CSE(AI&ML), GMRIT Deemed to be University, Rajam, India"),
            ("TPC Member", "Dr. Mohammed Misbahuddin", "Scientist-F & Head, C-DAC, Bangalore, India"),
            ("TPC Member", "Dr. D. Haritha", "Professor, Department of CSE, University College of Engineering Kakinada, JNTUK, India"),
            ("TPC Member", "Dr. T. Harikrishna", "Associate Professor, Department of CSE, Annamacharya University, Rajampet, India"),
            ("TPC Member", "Dr. Sushilatha Devi Mayanglambam", "Assistant Professor, Department of Computer Engineering, Mizoram University, Aizawl, India"),
            ("TPC Member", "Dr. Aswani Devi Aguru", "Assistant Professor, Department of Computer Applications, NIT Trichy, India"),
            ("TPC Member", "Dr. Damodar Reddy Edla", "Associate Professor, Department of CSE, NIT Goa, India"),
            ("TPC Member", "Dr. Kanwar Singh", "Professor, Department of CSE, NIT Trichy, India"),
            ("TPC Member", "Dr. Ramesh Babu Battula", "Associate Professor, Department of Computer Engineering, MNIT Jaipur, India"),
            ("TPC Member", "Dr. A. Chandra Sekahara Rao", "Professor, Department of CSE, IIT Dhanbad, India"),
            ("TPC Member", "Dr. D. Vivekananda Reddy", "Professor, Department of CSE, SVU College of Engineering, SVU Tirupathi, India"),
            ("TPC Member", "Dr. K. Lavanya", "Assistant Professor, Department of CSE, Acharya Nagarjuna University, India"),
            ("TPC Member", "Dr. B. Satyanarayana", "Professor, Department of CSE, SK University, India"),
            ("TPC Member", "Ts Dr Mohd Faizal Bin Abdollah", "Associate Professor, Faculty of Artificial Intelligence and Cyber Security, Universiti Teknikal Malaysia Melaka, Malaysia"),
            ("TPC Member", "Dr. Philippe Fournier-Viger", "Distinguished Professor, Shenzhen University, China"),
            ("TPC Member", "Dr. Pelin Angin Ülküer", "Associate Professor, Computer Engineering, Middle East Technical University, Turkey"),
            ("TPC Member", "Dr. J. Sudharsan", "Director, IIIRPD RoboTech LLP, Hyderabad, India"),
            ("TPC Member", "Mr. Uma Desu", "Chief AI Officer at Gen-AI Pioneer and CEO of Intelli-India LLP, Vijayawada, India"),
            ("TPC Member", "Mr. D. Sai Satish", "President, AIMER’s Society, Vijayawada, India"),
            ("TPC Member", "Mr. B.Y. Amith Kumar", "CEO, Savory Minds, New Delhi, India"),
            ("TPC Member", "M. Sharmila Devi", "Assistant Professor, Department of CSE, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("TPC Member", "S. Sadia Fatima", "Assistant Professor, Department of CSE(DS), Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("TPC Member", "G. Naga Pavani", "Assistant Professor, Department of CSE(AIML), Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("TPC Member", "P. Subba Rao", "Assistant Professor, Department of CSE, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("TPC Member", "M. Amareswara Kumar", "Assistant Professor, Department of CSE, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("TPC Member", "K. Jithendra", "Assistant Professor, Department of CSE(AI&ML), Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("TPC Member", "D. Nirosha", "Assistant Professor, Department of CSE(DS), Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
        ],
    },
    {
        "id": "finance-chairs",
        "title": "Finance Committee Chairs",
        "members": [
            ("Finance Chair", "S. Srikanth", "CA, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("Finance Chair", "Dr. B. Seshaiah", "Professor, Department of BS, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
        ],
    },
    {
        "id": "publicity",
        "title": "Publicity Committee",
        "members": [
            ("Publicity Committee", "Dr. Ajoy Kumar Khan", "Professor, Department of Computer Engineering, Mizoram University, Aizawl, India"),
            ("Publicity Committee", "Dr. K. Himabindu", "Associate Professor, Department of CSE, NIT Andhra Pradesh, India"),
            ("Publicity Committee", "Dr. B. Dastagiri Reddy", "Assistant Professor, NIT Karnataka, Surathkal, India"),
            ("Publicity Committee", "P. Jacob Vijaya Kumar", "Assistant Professor, Department of CSE(AIML), Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("Publicity Committee", "Dr. K. Nagaraju", "Assistant Professor, Department of CSE, IIITDM Kurnool, India"),
            ("Publicity Committee", "Dr. Nagavali Saka", "Assistant Professor, Department of CSE, KL University, India"),
            ("Publicity Committee", "Dr. Rajesh Kaluri", "Professor, Department of Software & Systems Engineering, VIT Vellore, India"),
            ("Publicity Committee", "Michael Georgiades", "Assistant Professor of Computer Networks and IoT, Neapolis University Pafos, Cyprus"),
            ("Publicity Committee", "Dr. P. V. S. S. R Chandra Mouli", "Professor, Department of Computer Science, Central University of Tamil Nadu, Thiruvarur, India"),
            ("Publicity Committee", "Dr. Duc-Tan Tran", "Professor and Vice Dean, Phenikaa University, Vietnam"),
            ("Publicity Committee", "Dr. Yu-Chen Hu", "Distinguished Professor, Tunghai University, Taiwan"),
            ("Publicity Committee", "Prof. Lalit Garg", "Professor, Information Systems, University of Malta, Malta"),
        ],
    },
    {
        "id": "publication-chairs",
        "title": "Publication Committee Chairs",
        "members": [
            ("Publication Chair", "Dr. J. David Sukeerthi Kumar", "Santhiram Engineering College, Nandyal, Andhra Pradesh, India"),
            ("Publication Chair", "Dr. Swetha Pesaru", "Treasurer, IEEE CIS Chapter, IEEE Hyderabad Section, Hyderabad, Telangana State, India"),
        ],
    },
    {
        "id": "publication",
        "title": "Publication Committee",
        "members": [
            ("Publication Committee", "Dr. P. Pavan Kumar", "Associate Professor, Department of AI&DS, ICFAITECH, IFHE, Hyderabad, India"),
            ("Publication Committee", "Mr. S.MD. Riyaz Naik", "Assistant Professor, Department of CSE, Santhiram Engineering College, Nandyal, Andhra Pradesh, India"),
            ("Publication Committee", "Mr. M. Ravichandra", "Assistant Professor, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("Publication Committee", "Mr. P.V. Jagadeeswara Prasad", "Assistant Professor, Department of CSE(DS), Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
        ],
    },
    {
        "id": "advisory",
        "title": "Advisory Committee",
        "members": [
            ("Advisory Committee", "Dr. M.Y. Veeresh", "Assistant Professor, Department of EEE, Kishkinda University, Ballari, India"),
            ("Advisory Committee", "Dr. Rajeev Srivatsava", "Professor, Department of CSE, IIT Varanasi, India"),
            ("Advisory Committee", "Dr. Ramakrishna Challa", "Professor, Department of CSE, NITTTR, Chandigarh, India"),
            ("Advisory Committee", "Prof. V. Sankar", "Immediate Past Chair, IEEE Anantapur Sub-Section, Anantapuramu, Andhra Pradesh, India"),
            ("Advisory Committee", "Dr. Athota Kavitha", "Vice Chair, IEEE CIS Hyderabad Section, Hyderabad, Telangana, India"),
            ("Advisory Committee", "Dr. Shaik Jumlesha", "Professor, Department of AI&DS, Annamacharya Institute of Technology and Sciences (Autonomous), Tirupati"),
            ("Advisory Committee", "Dr. Ambeshwar Kumar", "Assistant Professor, Department of CS&SE, GITAM, Visakhapatnam, India"),
            ("Advisory Committee", "Dr. Gaurav Raj", "Associate Professor, Department of CSE, Sharda University, India"),
            ("Advisory Committee", "Mr. Kaushal Bhatt", "Assistant Professor, Department of CSE, Birla Institute of Applied Sciences (BIAS) in Bhimtal, Nainital, Uttarakhand, India"),
            ("Advisory Committee", "Dr. B. Haritha", "Associate Professor, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("Advisory Committee", "Dr. G. Sowmya", "Associate Professor, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("Advisory Committee", "Dr. A. K. Neeraja Rani", "Associate Professor, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("Advisory Committee", "Dr. M. Imdad Ali", "Assistant Professor, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
            ("Advisory Committee", "Dr. N. Praveen Kumar", "Associate Professor, Department of ECE, Santhiram Engineering College (Autonomous), Nandyal, Andhra Pradesh, India"),
        ],
    },
]

NAV_SHORTCUTS = [
    ("#chief-patron", "Patrons"),
    ("#general-chairs", "General Chairs"),
    ("#steering", "Steering"),
    ("#tpc-chairs", "TPC Chairs"),
    ("#track-chairs", "Track Chairs"),
    ("#tpc", "Technical Program"),
    ("#finance-chairs", "Finance"),
    ("#publicity", "Publicity"),
    ("#publication-chairs", "Publication"),
    ("#advisory", "Advisory"),
]


def _render_group(group: dict) -> str:
    """Render one committee group section with cards and optional IEEE nomination note."""
    note_html = ""
    if group.get("note"):
        note_html = f'<div class="committee-note"><span>&#8505;&#65039;</span><span>{html.escape(group["note"])}</span></div>'

    cards = []
    for role, name, affiliation in group["members"]:
        cards.append(
            f"""          <div class="member-card">
            <div class="member-role">{html.escape(role)}</div>
            <div class="member-name">{html.escape(name)}</div>
            <div class="member-affiliation">{html.escape(affiliation)}</div>
          </div>"""
        )

    return f"""      <!-- {html.escape(group['title'])} -->
      <div class="committee-group" id="{html.escape(group['id'])}">
        <div class="committee-group-title">{html.escape(group['title'])}</div>
        {note_html}
        <div class="committee-grid">
{chr(10).join(cards)}
        </div>
      </div>"""


def build():
    nav_pills = "\n".join(
        f'        <a href="{href}" class="committee-nav-link">{html.escape(label)}</a>'
        for href, label in NAV_SHORTCUTS
    )
    groups_html = "\n\n".join(_render_group(g) for g in COMMITTEES)

    body = f"""
  <div class="page-banner">
    <div class="container page-banner-content">
      <div>
        <h1>Conference Committees</h1>
        <div class="breadcrumbs">
          <a href="index.html">Home</a> &gt; <a href="about.html">About Us</a> &gt; <span>Committees</span>
        </div>
      </div>
      <div style="font-size: 0.9rem; color: #fbbf24; font-weight: 600;">
        ICADIS 2028 Organizing, Technical &amp; Advisory Boards
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="section-header">
        <div class="section-subtitle">Conference Leadership</div>
        <h2 class="section-title">Conference Committees</h2>
        <div class="title-underline"></div>
        <p class="section-desc">Eminent academicians, visionary administrators, IEEE section leaders, and researchers guiding ICADIS 2028.</p>
      </div>

      <div class="committee-nav" aria-label="Committee Sections">
{nav_pills}
      </div>

{groups_html}

    </div>
  </section>
"""
    render_page("committee.html", "Conference Committees & Leadership", "committee", body)


if __name__ == "__main__":
    build()
