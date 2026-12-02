/**
 * ICADIS 2028 - Master JavaScript
 * Handles navigation, countdown timer, copy-to-clipboard, currency toggle, and interactions.
 */

document.addEventListener('DOMContentLoaded', () => {
  // Mobile Navigation Toggle
  const mobileToggle = document.getElementById('mobileToggle');
  const navMenu = document.getElementById('navMenu');

  if (mobileToggle && navMenu) {
    mobileToggle.addEventListener('click', (e) => {
      e.stopPropagation();
      navMenu.classList.toggle('open');
      const icon = mobileToggle.querySelector('svg');
      if (navMenu.classList.contains('open')) {
        mobileToggle.setAttribute('aria-expanded', 'true');
      } else {
        mobileToggle.setAttribute('aria-expanded', 'false');
      }
    });

    // Close when clicking outside
    document.addEventListener('click', (e) => {
      if (!navMenu.contains(e.target) && !mobileToggle.contains(e.target)) {
        navMenu.classList.remove('open');
      }
    });

    // Mobile dropdown toggle
    const dropdownItems = navMenu.querySelectorAll('.nav-item');
    dropdownItems.forEach((item) => {
      const link = item.querySelector('.nav-link');
      const menu = item.querySelector('.dropdown-menu');
      if (menu && link) {
        link.addEventListener('click', (e) => {
          if (window.innerWidth <= 768) {
            e.preventDefault();
            item.classList.toggle('open-dropdown');
          }
        });
      }
    });
  }

  // Countdown Timer to Full Paper Submission Deadline (30 September 2027)
  const targetDate = new Date('September 30, 2027 23:59:59 GMT+0530').getTime();

  function updateCountdown() {
    const now = new Date().getTime();
    const distance = targetDate - now;

    const daysEl = document.getElementById('cd-days');
    const hoursEl = document.getElementById('cd-hours');
    const minsEl = document.getElementById('cd-mins');
    const secsEl = document.getElementById('cd-secs');

    if (!daysEl) return;

    if (distance < 0) {
      daysEl.textContent = '00';
      hoursEl.textContent = '00';
      minsEl.textContent = '00';
      secsEl.textContent = '00';
      return;
    }

    const days = Math.floor(distance / (1000 * 60 * 60 * 24));
    const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
    const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
    const seconds = Math.floor((distance % (1000 * 60)) / 1000);

    daysEl.textContent = days < 10 ? '0' + days : days;
    hoursEl.textContent = hours < 10 ? '0' + hours : hours;
    minsEl.textContent = minutes < 10 ? '0' + minutes : minutes;
    secsEl.textContent = seconds < 10 ? '0' + seconds : seconds;
  }

  setInterval(updateCountdown, 1000);
  updateCountdown();

  // Copy to Clipboard Utility
  window.copyText = function(text, btnElement) {
    navigator.clipboard.writeText(text).then(() => {
      const originalText = btnElement.textContent;
      btnElement.textContent = 'Copied!';
      btnElement.style.backgroundColor = '#10b981';
      btnElement.style.color = '#ffffff';
      btnElement.style.borderColor = '#10b981';
      setTimeout(() => {
        btnElement.textContent = originalText;
        btnElement.style.backgroundColor = '';
        btnElement.style.color = '';
        btnElement.style.borderColor = '';
      }, 2000);
    }).catch(err => {
      console.error('Failed to copy: ', err);
    });
  };

  // Back to Top Button
  const backToTopBtn = document.getElementById('backToTop');
  if (backToTopBtn) {
    window.addEventListener('scroll', () => {
      if (window.scrollY > 300) {
        backToTopBtn.classList.add('show');
      } else {
        backToTopBtn.classList.remove('show');
      }
    });

    backToTopBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // Currency Switcher on Registration Page
  const inrBtn = document.getElementById('btnShowINR');
  const usdBtn = document.getElementById('btnShowUSD');
  const inrTable = document.getElementById('tableINR');
  const usdTable = document.getElementById('tableUSD');

  if (inrBtn && usdBtn && inrTable && usdTable) {
    inrBtn.addEventListener('click', () => {
      inrTable.style.display = 'block';
      usdTable.style.display = 'none';
      inrBtn.classList.add('btn-primary');
      inrBtn.classList.remove('btn-outline-primary');
      usdBtn.classList.remove('btn-primary');
      usdBtn.classList.add('btn-outline-primary');
    });

    usdBtn.addEventListener('click', () => {
      inrTable.style.display = 'none';
      usdTable.style.display = 'block';
      usdBtn.classList.add('btn-primary');
      usdBtn.classList.remove('btn-outline-primary');
      inrBtn.classList.remove('btn-primary');
      inrBtn.classList.add('btn-outline-primary');
    });
  }

  // Contact Form Submission linked directly to icadis2028@srecnandyal.edu.in
  const contactForm = document.getElementById('contactForm');
  if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
      e.preventDefault();

      const nameEl = document.getElementById('contactName');
      const emailEl = document.getElementById('contactEmail');
      const phoneEl = document.getElementById('contactPhone');
      const paperIdEl = document.getElementById('contactPaperId');
      const subjectEl = document.getElementById('contactSubject');
      const messageEl = document.getElementById('contactMessage');
      const feedbackEl = document.getElementById('formFeedback');
      const submitBtn = document.getElementById('btnSubmitForm');

      const name = nameEl ? nameEl.value.trim() : '';
      const email = emailEl ? emailEl.value.trim() : '';
      const phone = phoneEl ? phoneEl.value.trim() : '';
      const paperId = paperIdEl ? paperIdEl.value.trim() : '';
      const topic = subjectEl ? subjectEl.value : 'General Inquiry';
      const message = messageEl ? messageEl.value.trim() : '';

      if (!name || !email || !message) {
        alert('Please fill in all required fields (Name, Email, Message).');
        return;
      }

      // Format clean, professional email subject & body
      const emailSubject = `[ICADIS 2028 Query: ${topic}] From ${name}${paperId ? ' (Paper ID: ' + paperId + ')' : ''}`;
      const emailBody = `Dear ICADIS 2028 Secretariat,\n\n` +
                        `I have submitted an inquiry regarding ICADIS 2028:\n\n` +
                        `==================================================\n` +
                        `Sender Name:       ${name}\n` +
                        `Sender Email:      ${email}\n` +
                        `Phone / WhatsApp:  ${phone || 'Not provided'}\n` +
                        `Paper ID:          ${paperId || 'N/A'}\n` +
                        `Inquiry Category:  ${topic}\n` +
                        `==================================================\n\n` +
                        `Inquiry Details:\n` +
                        `${message}\n\n` +
                        `--------------------------------------------------\n` +
                        `Conference: ICADIS 2028 | Santhiram Engineering College (Autonomous)\n` +
                        `Official Email: icadis2028@srecnandyal.edu.in`;

      window.lastInquiryBody = emailBody;
      const mailtoUrl = `mailto:icadis2028@srecnandyal.edu.in?subject=${encodeURIComponent(emailSubject)}&body=${encodeURIComponent(emailBody)}`;
      const gmailUrl = `https://mail.google.com/mail/?view=cm&fs=1&to=icadis2028@srecnandyal.edu.in&su=${encodeURIComponent(emailSubject)}&body=${encodeURIComponent(emailBody)}`;

      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.innerHTML = '⏳ Transmitting to Secretariat...';
      }

      function resetSubmitButton() {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.innerHTML = '✉️ Send Inquiry to icadis2028@srecnandyal.edu.in &rarr;';
        }
      }

      function showSuccessFeedback() {
        if (feedbackEl) {
          feedbackEl.innerHTML = `
            <div style="display: flex; gap: 0.85rem; align-items: flex-start;">
              <div style="font-size: 1.6rem; line-height: 1;">✅</div>
              <div>
                <div style="font-weight: 700; font-size: 1.05rem; color: #065f46; margin-bottom: 0.35rem;">
                  Query Sent to icadis2028@srecnandyal.edu.in!
                </div>
                <div style="color: #047857; font-size: 0.9rem; line-height: 1.5;">
                  Thank you! Your inquiry has been transmitted to the ICADIS 2028 Secretariat. We will respond within 24–48 hours.
                </div>
              </div>
            </div>
          `;
          feedbackEl.style.display = 'block';
        }
        contactForm.reset();
      }

      function showDispatchOptions(customNotice) {
        if (feedbackEl) {
          const noticeText = customNotice || 'Direct server delivery is temporarily unavailable. Select your preferred way to transmit your message directly to the conference secretariat:';
          feedbackEl.innerHTML = `
            <div style="border-radius: 8px;">
              <div style="display: flex; gap: 0.75rem; align-items: center; margin-bottom: 0.5rem;">
                <span style="font-size: 1.4rem;">✉️</span>
                <strong style="font-size: 1.02rem; color: #065f46;">Dispatch Your Query to icadis2028@srecnandyal.edu.in:</strong>
              </div>
              <div style="font-size: 0.88rem; color: #047857; margin-bottom: 0.85rem; line-height: 1.5;">
                ${noticeText}
              </div>
              <div style="display: flex; gap: 0.6rem; flex-wrap: wrap;">
                <a href="${gmailUrl}" target="_blank" rel="noopener" class="btn btn-sm btn-primary" style="background: #ea4335 !important; border-color: #ea4335 !important; color: #ffffff !important; font-weight: 700;">
                  🚀 Open Gmail Compose (1-Click)
                </a>
                <a href="${mailtoUrl}" class="btn btn-sm btn-accent" style="font-weight: 700; color: #ffffff !important;">
                  📧 Open in Outlook / Mail App
                </a>
                <button type="button" class="btn btn-sm btn-outline-primary" onclick="copyText(window.lastInquiryBody, this)">
                  📋 Copy Query Details
                </button>
              </div>
            </div>
          `;
          feedbackEl.style.display = 'block';
        }
      }

      // Over HTTP/HTTPS (Vercel / custom domain), submit directly via FormSubmit AJAX API
      if (window.location.protocol.startsWith('http')) {
        fetch('https://formsubmit.co/ajax/icadis2028@srecnandyal.edu.in', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
          body: JSON.stringify({
            _subject: emailSubject,
            _template: 'table',
            _captcha: 'false',
            _replyto: email,
            Name: name,
            Email: email,
            Phone: phone || 'Not provided',
            Paper_ID: paperId || 'N/A',
            Category: topic,
            Message: message
          })
        })
        .then(res => res.json().then(data => ({ ok: res.ok, data })))
        .then(({ ok, data }) => {
          if (ok && data && (data.success === true || data.success === 'true')) {
            showSuccessFeedback();
          } else if (data && data.message && data.message.toLowerCase().includes('activation')) {
            showDispatchOptions('One-time activation is pending: please check <strong>icadis2028@srecnandyal.edu.in</strong> (Inbox/Spam) and click the <strong>Activate Form</strong> link from FormSubmit. Meanwhile, you can use the 1-click mail buttons below:');
          } else {
            showDispatchOptions();
          }
        })
        .catch(() => {
          showDispatchOptions();
        })
        .finally(() => {
          resetSubmitButton();
        });
      } else {
        // Local file:/// preview -> show 1-click Gmail / Mail App / Copy options
        showDispatchOptions();
        window.open(gmailUrl, '_blank');
        resetSubmitButton();
      }
    });
  }
});
