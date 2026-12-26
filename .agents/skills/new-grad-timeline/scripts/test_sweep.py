#!/usr/bin/env python3
"""Checks for sweep.py's rules: each case is a mistake a real run made or a title that has to pass. Run after any change
to the rules, then `sweep.py read --cached`, `sweep.py texts --rejudge` and compare the counts."""
from sweep import *

OK = ['Software Engineer', 'AI Engineer (Junior/Senior)', 'Member of Technical Staff', 'Software Engineer I', 'APX (New Grad 2027)', 'Technology Development Program 2027',
      'Software Engineer II', 'Software Engineer 2 - Kubernetes', 'Research Engineer, Safety', 'Research Engineer, Content Understanding', 'AIML Resident - Audio Algorithms',
      'Embedded Software Engineer, Camera, Level 3', 'Engineer, Site Reliability Engineering', 'SDE I', 'Jr. Java Developer', 'Forward Deployed Engineer', 'Quant Developer', 'SW Engineer', 'Software Engineer (New Grad Summer 2027)', 'Junior Java Engineer Requisition ID: 2026-132095',
      'Software Engineer I, Entry-Level (Graduation Date: Fall 2026-Summer 2027)', 'Engineer - Guest Feedback', 'Junior FDE',
      'QA Engineer', 'Software Test Engineer', 'SDET I', 'Sales Engineer', 'Solutions Engineer', 'Technical Support Engineer', 'Associate Customer Engineer',
      'Software Development Engineer (React/.NET) Requisition ID: 2026-124933 Application deadline: 2026-12-23']
NO = ['Senior Software Engineer', 'Software Engineer III', 'Software Engineer Intern', 'Mechanical Engineer I', 'Account Executive', 'Quality Control Technician', 'Software Engineer II - CTJ - Poly', 'Sr Software Engineer I/II', 'Solutions Architect',
      'Software Engineer - TS/SCI', '2026 Software Engineer New Grad', 'RN (New Grads Only)', 'Data Engineer 3', 'Audio Engineer', 'Software Engineer, Summer 2027', 'Process Engineer I', 'National Resident RN Med Surg https://platform.example.com/x']
PLACE = {'Chicago, IL': 'yes', 'Indianapolis, IN': 'yes', 'Wilmington, DE': 'yes', 'Lafayette, Indiana': 'yes', 'New York, London, Singapore': 'yes', 'Toronto, ON': 'yes', 'Montreal, QC': 'yes',
         'Singapore; Austin, TX': 'yes', '2 Locations': 'maybe', 'Pune, MH, in': 'no', 'Remote - India': 'no', 'Albuquerque, New Mexico': 'yes', 'Remote, New Mexico': 'yes', 'Remote (US, UK)': 'yes', 'Mexico City, Mexico': 'no', 'Haifa, Haifa District, IL': 'no', 'London, United Kingdom': 'no', 'Remote, Poland': 'no'}
CODEY = ' We write software in Python and Java and ship APIs on AWS.' * 12
RULE = [('Software Engineer', '5+ years of experience in software development.', 'no'), ('Software Engineer', '2+ years of experience in software development.', 'yes'),
        ('Software Engineer II', 'Requires 4+ years of experience in software.', 'no'), ('Software Engineer', 'Up to 7 years of experience using C++.', 'yes'),
        ('Software Engineer', "Bachelor's degree, OR 3+ years of relevant work experience.", 'ask'), ('Software Engineer', 'Must be a U.S. citizen.', 'no'),
        ('Software Engineer', 'E-Verify is operated by the U.S. Citizenship and Immigration Services. 1+ years of experience in software.', 'yes')]
RULE += [('Software Engineer', 'Must be a U.S. Person due to required access to export-controlled information.', 'no'),
         ('Software Engineer', 'Eligibility Requirements: U.S. Citizen Clearance Requirement: Top Secret clearance.', 'no'),
         ('Software Engineer', 'US Citizenship: applicants must provide proof of U.S. citizenship.', 'no'),
         ('Software Engineer', 'Must have an active Top Secret clearance; SCI preferred.', 'no'),
         ('Software Engineer', 'Preferred Qualifications: Python. Active TS clearance required; SCI preferred.', 'no'),
         ('Software Engineer, New Grad', 'What We Value: Teamwork. Active US Security clearance, or eligibility and willingness to obtain a US Security clearance. What We Require: Engineering background.', 'ask'),
         ('Software Engineer, New Grad', 'What We Value: Teamwork. What We Require: Active US Security clearance or eligibility and willingness to obtain a US Security clearance.', 'no'),
         ('Software Engineer', 'What We Value: Active US Security clearance. Requirements: Python and SQL.', 'ask'),
         ('Software Engineer', 'Preferred Qualifications: Active Secret security clearance. You must be able to travel.', 'ask'),
         ('Software Engineer', 'Nice to have: ability to obtain a Secret clearance. Required Skills: Python.', 'ask'),
         ('Software Engineer II', '2+ years of experience in software development.', 'yes'), ('Software Engineer II', 'We build things.', 'ask'),
         ('Software Engineer', 'This is an entry-level role. Requires 5+ years of software development experience.', 'ask')]
RULE += [('Forward Deployed Engineer', 'This position requires an active U.S. government clearance (TS/SCI preferred).', 'no'),
         ('SAP Developer', 'Eligibility: US Citizens only (no dual citizenship). 1+ years of software experience.', 'no'),
         ('Software Engineer', 'Minimum Clearance Required to Start: None. 1+ years of experience in software.', 'yes'),
         ('Software Engineer', 'There are Security Clearance requirements for Engagement Teams handling sensitive work. 1+ years of experience in software.', 'yes')]
AREA = {'Toronto, ON, CA': ['Toronto'], 'Toronto, CA': ['Toronto'], 'Vancouver, BC, CA': ['Vancouver'], 'Toronto, Ontario, Canada': ['Toronto'], 'Montreal, Quebec, CA': ['Quebec'],
        'Richmond, Canada': [], 'Ontario, CA': ['LA'], 'Richmond, CA': ['Bay Area'], 'Waterloo, Ontario, Canada': [], 'Remote - Indiana': ['Remote'], 'Remote, New Mexico': ['Remote'],
        'Remote (US, UK)': ['Remote'], 'Remote - India': [], 'Remote, Mexico': [], 'Brooklyn Park, MN': [], 'San Francisco, CA': ['Bay Area'], 'Vancouver, WA': []}
ROLES = ['QA Engineer', 'Sales Engineer', 'Solutions Engineer', 'Technical Support Engineer', 'Embedded Software Engineer', 'SDET', 'Software Engineer II']
LONG = 'Requires 1 year of experience with software. ' + ' '.join(f'Experience with tool number {n} at a professional level.' for n in range(60)) + ' You must be a U.S. citizen or lawful permanent resident.'
KEYS = [('https://careers.roblox.com/jobs/8469704?gh_jid=8469704', 'https://job-boards.greenhouse.io/roblox/jobs/8469704')]
bad = [f'title should pass: {t}: {title_verdict(t)}' for t in OK if title_verdict(t)] + [f'title should fail: {t}' for t in NO if not title_verdict(t)]
bad += [f'place {l}: {place(l)}, want {w}' for l, w in PLACE.items() if place(l) != w]
bad += [f'rule {t} / {x[:50]}: {rule(t, x + CODEY)}, want {w}' for t, x, w in RULE if rule(t, x + CODEY)[0] != w]
bad += [f'areas {l}: {areas_of(l)}, want {w}' for l, w in AREA.items() if areas_of(l) != w]
bad += [f'is_role should accept: {t}' for t in ROLES if not is_role(t)]
bad += ['excerpt cut the eligibility line'] if 'permanent resident' not in excerpt(LONG) else []
bad += [f'keys differ: {a} {b}' for a, b in KEYS if pkey(a) != pkey(b)]
print('\n'.join(bad) or 'all rule checks pass')
sys.exit(bool(bad))
