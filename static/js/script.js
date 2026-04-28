/* ═══════════════════════════════════════════════════════════
   ALEX MERCER PORTFOLIO — MAIN JAVASCRIPT
   Features: Particles, Typing, Counters, Tilt, Cursor, AOS,
             Dark Mode, Scroll FX, Skill Bars, Parallax
   ═══════════════════════════════════════════════════════════ */

'use strict';

// ─── Init AOS ────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  AOS.init({
    duration: 800,
    easing: 'ease-out-cubic',
    once: true,
    offset: 60,
  });

  initParticles();
  initCustomCursor();
  initScrollFX();
  initTyping();
  initCounters();
  initSkillBars();
  initTilt();
  initTheme();
  initNavScroll();
  initBackToTop();
  initParallax();
});

// ─── Particle Canvas ─────────────────────────────────────────
function initParticles() {
  const canvas = document.getElementById('particleCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  let W, H, particles = [];
  const COUNT = 80;
  const PRIMARY = '#05e8fc';

  function resize() {
    W = canvas.width = window.innerWidth;
    H = canvas.height = window.innerHeight;
  }
  resize();
  window.addEventListener('resize', resize);

  class Particle {
    constructor() { this.reset(); }
    reset() {
      this.x = Math.random() * W;
      this.y = Math.random() * H;
      this.size = Math.random() * 1.5 + 0.3;
      this.speedX = (Math.random() - 0.5) * 0.4;
      this.speedY = (Math.random() - 0.5) * 0.4;
      this.opacity = Math.random() * 0.5 + 0.1;
      this.life = Math.random() * 200 + 100;
      this.maxLife = this.life;
    }
    update() {
      this.x += this.speedX;
      this.y += this.speedY;
      this.life--;
      if (this.life <= 0 || this.x < 0 || this.x > W || this.y < 0 || this.y > H) this.reset();
    }
    draw() {
      ctx.save();
      ctx.globalAlpha = this.opacity * (this.life / this.maxLife);
      ctx.fillStyle = PRIMARY;
      ctx.shadowBlur = 4;
      ctx.shadowColor = PRIMARY;
      ctx.beginPath();
      ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }
  }

  for (let i = 0; i < COUNT; i++) particles.push(new Particle());

  function connectParticles() {
    for (let i = 0; i < particles.length; i++) {
      for (let j = i + 1; j < particles.length; j++) {
        const dx = particles[i].x - particles[j].x;
        const dy = particles[i].y - particles[j].y;
        const dist = Math.sqrt(dx * dx + dy * dy);
        if (dist < 120) {
          ctx.save();
          ctx.globalAlpha = (1 - dist / 120) * 0.15;
          ctx.strokeStyle = PRIMARY;
          ctx.lineWidth = 0.5;
          ctx.beginPath();
          ctx.moveTo(particles[i].x, particles[i].y);
          ctx.lineTo(particles[j].x, particles[j].y);
          ctx.stroke();
          ctx.restore();
        }
      }
    }
  }

  function animate() {
    ctx.clearRect(0, 0, W, H);
    particles.forEach(p => { p.update(); p.draw(); });
    connectParticles();
    requestAnimationFrame(animate);
  }
  animate();
}

// ─── Custom Cursor ────────────────────────────────────────────
function initCustomCursor() {
  const glow = document.getElementById('cursorGlow');
  const dot = document.getElementById('cursorDot');
  if (!glow || !dot || window.innerWidth < 768) return;

  let mx = 0, my = 0, gx = 0, gy = 0;
  document.addEventListener('mousemove', e => { mx = e.clientX; my = e.clientY; });

  function animateCursor() {
    gx += (mx - gx) * 0.12;
    gy += (my - gy) * 0.12;
    glow.style.left = (gx - 20) + 'px';
    glow.style.top = (gy - 20) + 'px';
    dot.style.left = (mx - 3) + 'px';
    dot.style.top = (my - 3) + 'px';
    requestAnimationFrame(animateCursor);
  }
  animateCursor();

  // Scale on hover interactive elements
  document.querySelectorAll('a, button, .glass-card, .filter-btn').forEach(el => {
    el.addEventListener('mouseenter', () => {
      glow.style.transform = 'scale(2)';
      glow.style.borderColor = 'rgba(5, 232, 252, 0.6)';
    });
    el.addEventListener('mouseleave', () => {
      glow.style.transform = 'scale(1)';
      glow.style.borderColor = '';
    });
  });
}

// ─── Scroll FX ────────────────────────────────────────────────
function initScrollFX() {
  const bar = document.getElementById('scrollProgress');
  window.addEventListener('scroll', () => {
    const scrollTop = document.documentElement.scrollTop;
    const scrollH = document.documentElement.scrollHeight - window.innerHeight;
    if (bar) bar.style.width = (scrollTop / scrollH * 100) + '%';
  }, { passive: true });
}

// ─── Navbar Scroll ────────────────────────────────────────────
function initNavScroll() {
  const nav = document.getElementById('mainNav');
  window.addEventListener('scroll', () => {
    if (nav) nav.classList.toggle('scrolled', window.scrollY > 60);
  }, { passive: true });
}

// ─── Typing Animation ─────────────────────────────────────────
function initTyping() {
  const el = document.getElementById('typingText');
  if (!el || !window.typingWords) return;

  const words = window.typingWords;
  let wi = 0, ci = 0, deleting = false;

  function type() {
    const word = words[wi];
    if (!deleting) {
      el.textContent = word.substring(0, ci + 1);
      ci++;
      if (ci === word.length) { deleting = true; setTimeout(type, 2000); return; }
    } else {
      el.textContent = word.substring(0, ci - 1);
      ci--;
      if (ci === 0) {
        deleting = false;
        wi = (wi + 1) % words.length;
        setTimeout(type, 500);
        return;
      }
    }
    setTimeout(type, deleting ? 60 : 100);
  }
  setTimeout(type, 800);
}

// ─── Animated Counters ────────────────────────────────────────
function initCounters() {
  const counters = document.querySelectorAll('.stat-number');
  if (!counters.length) return;

  const obs = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const el = entry.target;
        const target = parseInt(el.dataset.target) || 0;
        const suffix = el.querySelector('.stat-suffix')?.textContent || '';
        let current = 0;
        const step = Math.ceil(target / 60);
        const update = () => {
          current = Math.min(current + step, target);
          el.innerHTML = current + '<span class="stat-suffix">' + suffix + '</span>';
          if (current < target) requestAnimationFrame(update);
        };
        requestAnimationFrame(update);
        obs.unobserve(el);
      }
    });
  }, { threshold: 0.5 });

  counters.forEach(c => obs.observe(c));
}

// ─── Skill Bars ───────────────────────────────────────────────
function initSkillBars() {
  const fills = document.querySelectorAll('.skill-bar-fill');
  if (!fills.length) return;

  const obs = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const fill = entry.target;
        setTimeout(() => {
          fill.style.width = (fill.dataset.width || 0) + '%';
        }, 200);
        obs.unobserve(fill);
      }
    });
  }, { threshold: 0.3 });

  fills.forEach(f => obs.observe(f));
}

// ─── Card Tilt Effect ─────────────────────────────────────────
function initTilt() {
  document.querySelectorAll('[data-tilt]').forEach(card => {
    const max = parseFloat(card.dataset.tiltMax) || 10;

    card.addEventListener('mousemove', e => {
      const rect = card.getBoundingClientRect();
      const cx = rect.left + rect.width / 2;
      const cy = rect.top + rect.height / 2;
      const dx = (e.clientX - cx) / (rect.width / 2);
      const dy = (e.clientY - cy) / (rect.height / 2);
      card.style.transform = `perspective(800px) rotateX(${-dy * max}deg) rotateY(${dx * max}deg) translateY(-4px)`;
    });

    card.addEventListener('mouseleave', () => {
      card.style.transform = 'perspective(800px) rotateX(0) rotateY(0) translateY(0)';
      card.style.transition = 'transform 0.5s ease';
      setTimeout(() => card.style.transition = '', 500);
    });
  });
}

// ─── Dark / Light Theme ───────────────────────────────────────
function initTheme() {
  const btn = document.getElementById('themeToggle');
  const icon = document.getElementById('themeIcon');
  if (!btn) return;

  const saved = localStorage.getItem('theme') || 'dark';
  setTheme(saved);

  btn.addEventListener('click', () => {
    const current = document.documentElement.getAttribute('data-theme');
    setTheme(current === 'dark' ? 'light' : 'dark');
  });

  function setTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('theme', theme);
    if (icon) {
      icon.className = theme === 'dark' ? 'bi bi-sun-fill' : 'bi bi-moon-stars-fill';
    }
  }
}

// ─── Back to Top ──────────────────────────────────────────────
function initBackToTop() {
  const btn = document.getElementById('backToTop');
  if (!btn) return;

  window.addEventListener('scroll', () => {
    btn.classList.toggle('visible', window.scrollY > 400);
  }, { passive: true });

  btn.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
}

// ─── Parallax ─────────────────────────────────────────────────
function initParallax() {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  const orbs = document.querySelectorAll('.orb');
  window.addEventListener('mousemove', e => {
    const mx = (e.clientX / window.innerWidth - 0.5) * 2;
    const my = (e.clientY / window.innerHeight - 0.5) * 2;
    orbs.forEach((orb, i) => {
      const depth = (i + 1) * 12;
      orb.style.transform = `translate(${mx * depth}px, ${my * depth}px) scale(1)`;
    });
  }, { passive: true });
}

// ─── Smooth Nav Reveal ────────────────────────────────────────
(function() {
  let lastY = 0;
  const nav = document.getElementById('mainNav');
  window.addEventListener('scroll', () => {
    if (!nav) return;
    const y = window.scrollY;
    if (y > lastY && y > 100) {
      nav.style.transform = 'translateY(-100%)';
    } else {
      nav.style.transform = 'translateY(0)';
    }
    lastY = y;
  }, { passive: true });
  if (nav) nav.style.transition = 'transform 0.3s ease, background 0.3s, padding 0.3s, box-shadow 0.3s';
})();
