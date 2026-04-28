"""
Generate a polished, dark-themed PDF resume for Alex Mercer.
Uses raw canvas drawing for full layout control — no overflow issues.
"""

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
import os

OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'files', 'resume.pdf')
os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)

C_BG      = colors.HexColor('#0a0c12')
C_SIDEBAR = colors.HexColor('#0d1520')
C_CARD    = colors.HexColor('#111827')
C_PRI     = colors.HexColor('#05e8fc')
C_DIM     = colors.HexColor('#0ab5c8')
C_WHITE   = colors.HexColor('#e8eaf0')
C_GREY    = colors.HexColor('#6C7293')
C_DTXT    = colors.HexColor('#9ca3af')
C_GREEN   = colors.HexColor('#10b981')
C_BORDER  = colors.HexColor('#1e3a3e')
C_HEAD    = colors.HexColor('#0f1623')

W, H = A4
SIDE_W  = 162
MAIN_X  = SIDE_W + 12
MAIN_W  = W - MAIN_X - 18
TOP_H   = 118

def clr(h): return colors.HexColor(h)

def rr(c, x, y, w, h, r=4, fc=None, sc=None, lw=0.5):
    if fc: c.setFillColor(fc)
    if sc: c.setStrokeColor(sc); c.setLineWidth(lw)
    c.roundRect(x, y, w, h, r, fill=1 if fc else 0, stroke=1 if sc else 0)

def ln(c, x1, y1, x2, y2, col=None, lw=0.5):
    if col: c.setStrokeColor(col)
    c.setLineWidth(lw)
    c.line(x1, y1, x2, y2)

def tx(c, x, y, s, font='Helvetica', size=9, col=None, align='left'):
    c.setFont(font, size)
    if col: c.setFillColor(col)
    if align == 'center': c.drawCentredString(x, y, s)
    elif align == 'right': c.drawRightString(x, y, s)
    else: c.drawString(x, y, s)

def skill_bar(c, x, y, label, pct, bw=128):
    tx(c, x, y+3, label, size=7.2, col=C_WHITE)
    tx(c, x+bw, y+3, f'{pct}%', size=6.8, col=C_PRI, align='right')
    rr(c, x, y-1.5, bw, 3, r=1.5, fc=C_BORDER)
    rr(c, x, y-1.5, bw*pct/100, 3, r=1.5, fc=C_PRI)

def sec_label(c, x, y, label, width):
    c.setFillColor(C_PRI); c.circle(x+3, y+4, 2.5, fill=1, stroke=0)
    tx(c, x+9, y, label.upper(), font='Helvetica-Bold', size=7.2, col=C_PRI)
    lw2 = c.stringWidth(label.upper(), 'Helvetica-Bold', 7.2)
    ln(c, x+13+lw2, y+3, x+width, y+3, col=C_PRI, lw=0.35)

def pill(c, x, y, label, col=None):
    if col is None: col = C_PRI
    pw = c.stringWidth(label, 'Helvetica-Bold', 6.2) + 8
    c.setStrokeColor(col); c.setLineWidth(0.35)
    c.roundRect(x, y, pw, 9, 4.5, fill=0, stroke=1)
    tx(c, x+4, y+1.5, label, font='Helvetica-Bold', size=6.2, col=col)
    return pw + 4

def blt(c, x, y, txt, width, fs=7.8):
    c.setFillColor(C_PRI); c.circle(x+3, y+3, 1.4, fill=1, stroke=0)
    words = txt.split()
    lines, cur = [], ''
    for w in words:
        t = (cur+' '+w).strip()
        if c.stringWidth(t, 'Helvetica', fs) < width-12: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    for i, ln2 in enumerate(lines):
        tx(c, x+10, y-i*10.5, ln2, size=fs, col=C_DTXT)
    return len(lines)*10.5 + 2

def wrap(c, x, y, txt, width, font='Helvetica', fs=8.5, col=None, lh=12):
    if col is None: col = C_DTXT
    words = txt.split()
    lines, cur = [], ''
    for w in words:
        t = (cur+' '+w).strip()
        if c.stringWidth(t, font, fs) < width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    for i, ln2 in enumerate(lines):
        tx(c, x, y-i*lh, ln2, font=font, size=fs, col=col)
    return len(lines)*lh + 2

def draw_bg(c):
    c.setFillColor(C_BG); c.rect(0,0,W,H,fill=1,stroke=0)
    c.setFillColor(C_SIDEBAR); c.rect(0,0,SIDE_W,H,fill=1,stroke=0)
    c.setFillColor(C_PRI); c.rect(SIDE_W-0.5, 0, 1, H, fill=1, stroke=0)
    c.setFillColor(C_HEAD); c.rect(0, H-TOP_H, W, TOP_H, fill=1, stroke=0)
    c.setFillColor(C_PRI); c.rect(0, H-TOP_H-0.8, W, 1, fill=1, stroke=0)
    # corner brackets
    c.setStrokeColor(C_PRI); c.setLineWidth(1.1)
    c.line(W-20, H-10, W-6, H-10); c.line(W-6, H-10, W-6, H-24)
    c.line(8, 20, 2, 20); c.line(2, 20, 2, 32)
    # footer
    c.setFillColor(C_HEAD); c.rect(0,0,W,20,fill=1,stroke=0)
    c.setFillColor(C_PRI); c.rect(0,20,W,0.5,fill=1,stroke=0)
    tx(c, W/2, 6, 'alex@mercer.dev  ·  github.com/alexmercer  ·  linkedin.com/in/alexmercer  ·  San Francisco, CA',
       font='Helvetica', size=6.2, col=C_GREY, align='center')
    # subtle dots on main area
    c.setFillColor(clr('#05e8fc07'))
    for gx in range(int(MAIN_X), int(W-15), 16):
        for gy in range(24, int(H-TOP_H-8), 16):
            c.circle(gx, gy, 0.5, fill=1, stroke=0)

def draw_header(c):
    # Avatar
    ax, ay = 60, H-58
    c.setFillColor(C_CARD); c.circle(ax, ay, 36, fill=1, stroke=0)
    c.setStrokeColor(C_PRI); c.setLineWidth(1.5)
    c.circle(ax, ay, 36, fill=0, stroke=1)
    # Dashed inner ring
    c.setStrokeColor(clr('#05e8fc40')); c.setLineWidth(0.5)
    c.circle(ax, ay, 40, fill=0, stroke=1)
    tx(c, ax, ay-8, 'AM', font='Helvetica-Bold', size=20, col=C_PRI, align='center')
    tx(c, ax, ay-19, '</>', font='Helvetica-Bold', size=7.5, col=C_GREY, align='center')
    tx(c, ax, ay+30, '{ dev }', font='Helvetica-Bold', size=7, col=clr('#05e8fc60'), align='center')

    # Name
    c.setFont('Helvetica-Bold', 25); c.setFillColor(C_WHITE)
    c.drawString(SIDE_W+12, H-38, 'Alex Mercer')
    nw = c.stringWidth('Alex Mercer', 'Helvetica-Bold', 25)
    c.setFillColor(C_PRI); c.rect(SIDE_W+12, H-42, nw, 1.2, fill=1, stroke=0)

    tx(c, SIDE_W+12, H-56, 'Full-Stack Developer  ·  Creative Technologist', font='Helvetica', size=10.5, col=C_DIM)

    # Contact pills
    chips = [('✉', 'alex@mercer.dev'), ('📍', 'San Francisco, CA'), ('⌥', 'github.com/alexmercer')]
    cx = SIDE_W + 12
    for ico, val in chips:
        label = f'{ico}  {val}'
        cw = c.stringWidth(label, 'Helvetica', 7.2) + 14
        rr(c, cx, H-80, cw, 13, r=6, fc=clr('#05e8fc0e'), sc=clr('#05e8fc35'), lw=0.4)
        tx(c, cx+7, H-75, label, font='Helvetica', size=7.2, col=C_WHITE)
        cx += cw + 6
        if cx > W - 90: break

    # Availability
    rr(c, SIDE_W+12, H-100, 155, 13, r=6, fc=clr('#10b98118'), sc=clr('#10b98150'), lw=0.45)
    c.setFillColor(C_GREEN); c.circle(SIDE_W+21, H-93, 2.8, fill=1, stroke=0)
    tx(c, SIDE_W+28, H-97, 'Open to new opportunities', font='Helvetica-Bold', size=7.5, col=C_GREEN)

def draw_sidebar(c):
    sx = 8
    sy = H - TOP_H - 16

    sec_label(c, sx, sy, 'Core Skills', SIDE_W-14); sy -= 15
    for name, pct in [('Python / Flask / Django',92),('JavaScript / TS',88),
                       ('React / Next.js',85),('UI / UX Design',80),
                       ('AI / ML',75),('DevOps / Docker',70)]:
        skill_bar(c, sx, sy, name, pct, bw=SIDE_W-20); sy -= 13
    sy -= 5

    sec_label(c, sx, sy, 'Certifications', SIDE_W-14); sy -= 13
    for cn, cm in [('AWS Solutions Architect','Amazon · 2023'),('TensorFlow Developer','Google · 2022'),
                   ('Meta React Developer','Meta · 2022'),('Docker & Kubernetes','CNCF · 2021')]:
        tx(c, sx, sy, cn, font='Helvetica-Bold', size=7.2, col=C_WHITE); sy -= 10
        tx(c, sx, sy, cm, font='Helvetica', size=6.8, col=C_GREY); sy -= 11
    sy -= 5

    sec_label(c, sx, sy, 'Technologies', SIDE_W-14); sy -= 13
    tech = ['Python','JS','TypeScript','React','Next.js','Flask','Django',
            'FastAPI','Node.js','PostgreSQL','MongoDB','Redis','Docker','AWS','GCP','Git','Figma']
    tx2 = sx
    for t in tech:
        pw = pill(c, tx2, sy, t)
        tx2 += pw
        if tx2 > SIDE_W - 22:
            tx2 = sx; sy -= 12
    sy -= 16

    sec_label(c, sx, sy, 'Languages', SIDE_W-14); sy -= 13
    for lang, lvl in [('English','Native'),('Spanish','Fluent'),('French','Basic')]:
        tx(c, sx, sy, lang, font='Helvetica-Bold', size=7.5, col=C_WHITE)
        lw2 = c.stringWidth(lvl,'Helvetica',7) + 8
        rr(c, SIDE_W-lw2-8, sy-1, lw2+4, 10, r=5, fc=clr('#05e8fc12'))
        tx(c, SIDE_W-lw2-5, sy+0.5, lvl, font='Helvetica', size=7, col=C_PRI)
        sy -= 12
    sy -= 5

    sec_label(c, sx, sy, 'Achievements', SIDE_W-14); sy -= 13
    for em, an, ay in [('🏆','Awwwards Site of Day','2023'),('🥇','HackMIT Grand Prize','2020'),
                        ('⭐','2K+ GitHub Stars','2024'),('📝','15K Blog Subscribers','2024')]:
        tx(c, sx, sy, f'{em}  {an}', font='Helvetica-Bold', size=7.2, col=C_WHITE)
        tx(c, SIDE_W-12, sy, ay, font='Helvetica', size=6.8, col=C_GREY, align='right')
        sy -= 12
    sy -= 5

    sec_label(c, sx, sy, 'Interests', SIDE_W-14); sy -= 13
    for intr in ['Generative Art','Open Source','Hiking','Game Dev','Tech Writing']:
        c.setFillColor(C_PRI); c.circle(sx+3, sy+3, 1.4, fill=1, stroke=0)
        tx(c, sx+9, sy, intr, font='Helvetica', size=7.5, col=C_DTXT); sy -= 11

def draw_main(c):
    mx = MAIN_X; mw = MAIN_W
    my = H - TOP_H - 16

    sec_label(c, mx, my, 'Professional Summary', mw); my -= 15
    summary = ('Results-driven Full-Stack Developer & Creative Technologist with 6+ years delivering '
               'scalable web apps, AI-powered tools, and immersive digital experiences for startups '
               'and Fortune 500 companies. Passionate about clean architecture and beautiful UI.')
    h = wrap(c, mx, my, summary, mw, fs=8.2, lh=11.5); my -= h + 6

    sec_label(c, mx, my, 'Work Experience', mw); my -= 15

    jobs = [
        ('Senior Full-Stack Developer','NovaTech Solutions  ·  San Francisco, CA','2024 – Present',[
            'Architected microservices platform serving 50K+ users with 99.9% uptime.',
            'Cut API latency 40% through Redis caching & query optimisation.',
            'Integrated GPT-4 features, boosting engagement 30%; mentored 5 engineers.',
        ]),
        ('Full-Stack Engineer','Creative Labs Inc.  ·  Remote','2022 – 2024',[
            'Delivered 15+ production apps across fintech, health & e-commerce.',
            'Built real-time tools handling 10K+ concurrent WebSocket connections.',
            'Reduced cloud costs $45K/year; led design system across 8 projects.',
        ]),
        ('Frontend Developer','PixelForge Studio  ·  New York, NY','2021 – 2022',[
            'Created Three.js immersive experiences for Nike & Adobe campaigns.',
            'Implemented GSAP animations increasing engagement by 45%.',
            'Delivered WCAG 2.1 AA-compliant interfaces on all projects.',
        ]),
    ]
    for title, co, dates, bullets in jobs:
        tx(c, mx, my, title, font='Helvetica-Bold', size=9.5, col=C_WHITE)
        dw = c.stringWidth(dates,'Helvetica',7.2)+10
        rr(c, mx+mw-dw, my-1.5, dw, 11, r=5, fc=clr('#05e8fc0e'), sc=clr('#05e8fc30'), lw=0.4)
        tx(c, mx+mw-dw+5, my+0.5, dates, font='Helvetica', size=7.2, col=C_PRI)
        my -= 12
        tx(c, mx, my, co, font='Helvetica-Oblique', size=8, col=C_DIM); my -= 12
        for b in bullets:
            h2 = blt(c, mx, my, b, mw); my -= h2
        my -= 5

    sec_label(c, mx, my, 'Education', mw); my -= 15
    tx(c, mx, my, 'B.S. Computer Science', font='Helvetica-Bold', size=9.5, col=C_WHITE)
    dw2 = c.stringWidth('2017 – 2021','Helvetica',7.2)+10
    rr(c, mx+mw-dw2, my-1.5, dw2, 11, r=5, fc=clr('#05e8fc0e'), sc=clr('#05e8fc30'), lw=0.4)
    tx(c, mx+mw-dw2+5, my+0.5, '2017 – 2021', font='Helvetica', size=7.2, col=C_PRI)
    my -= 12
    tx(c, mx, my, 'Massachusetts Institute of Technology (MIT)  ·  Cambridge, MA',
       font='Helvetica-Oblique', size=8, col=C_DIM); my -= 12
    for b in ["Graduated with Honours — GPA 3.89/4.0",
              "Focus: Human-Computer Interaction & Distributed Systems",
              "Dean's List 2019–2021 · Senior Thesis on CRDTs"]:
        h3 = blt(c, mx, my, b, mw); my -= h3
    my -= 6

    sec_label(c, mx, my, 'Selected Projects', mw); my -= 14
    projects = [
        ('NeuralCanvas', ['Python','TensorFlow','React','FastAPI'],
         'AI generative-art platform transforming text prompts into high-res artwork using diffusion models.'),
        ('FlowBoard', ['React','Node.js','Socket.io','PostgreSQL'],
         'Real-time collaborative Kanban tool with AI task suggestions; handles 10K+ concurrent users.'),
        ('CryptoLens', ['Python','Flask','ML','MongoDB'],
         'Crypto portfolio tracker with LSTM price predictions and social sentiment analysis.'),
    ]
    for pname, ptechs, pdesc in projects:
        tx(c, mx, my, pname, font='Helvetica-Bold', size=8.8, col=C_WHITE)
        px2 = mx + c.stringWidth(pname,'Helvetica-Bold',8.8) + 8
        for pt in ptechs:
            pw2 = pill(c, px2, my-1.5, pt, col=C_DIM); px2 += pw2
        my -= 11
        h4 = wrap(c, mx, my, pdesc, mw, fs=7.8, lh=11, col=C_DTXT); my -= h4 + 3

def build():
    c = canvas.Canvas(OUT_PATH, pagesize=A4)
    c.setTitle('Alex Mercer — Resume')
    c.setAuthor('Alex Mercer')
    c.setSubject('Full-Stack Developer & Creative Technologist')
    draw_bg(c); draw_header(c); draw_sidebar(c); draw_main(c)
    c.save()
    print(f'PDF generated -> {OUT_PATH}')

if __name__ == '__main__':
    build()
