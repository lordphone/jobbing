# ATS Baseline: How Large-Company Applicant Tracking Systems Store Resumes Across Multiple Applications

Research date: 2026-10-22. Vendor docs cited are current web versions as of this date unless noted. Several vendor knowledge bases (Oracle My Oracle Support, parts of iCIMS/Workday) are login-gated, so some answers are partial.

## Q1. In each major ATS, is the resume snapshotted per application, or does a new upload replace the candidate-level resume visible on prior applications?

### Takeaway
The dominant enterprise pattern is "one person/candidate record, many applications, with the resume attached to (or frozen with) each application." Where vendor documentation is explicit (Lever, Greenhouse API, SAP SuccessFactors, Workday employer FAQs), a resume uploaded later does NOT rewrite the resume on an application already submitted. A newer upload usually becomes the default for the *next* application and may appear on the candidate-level profile, so recruiters who open the person record can often see that newer files exist.

### Cited Findings

**Lever (explicit: per-opportunity resume)**
- Lever says each candidate should have a single profile, and that profile "can then be associated with multiple opportunities." The opportunity holds "opportunity-specific information such as the posting title, the resume the candidate provided with their application, as well as the opportunity's stage, origin, and source." — [Lever Help: candidate profiles vs opportunities](https://help.lever.co/hc/en-us/articles/20087320573469) (text from search-result extract. The direct page fetch failed to render, so this was not checked against the full page.)
- Contact information on the profile is "cumulative, meaning it is pulled from all opportunities the candidate has been associated with." — [same Lever article](https://help.lever.co/hc/en-us/articles/20087320573469)
- Lever automatically prevents duplicate profiles when a candidate applies to multiple postings with the same email. — [Lever Help: merging duplicate profiles](https://help.lever.co/hc/en-us/articles/20087359244189)
- Archiving one opportunity leaves the candidate's other opportunities active, so they can be evaluated "for their other applications." — [Lever Help: bulk archiving](https://help.lever.co/hc/en-us/articles/20087318068893)

**Greenhouse (explicit in API: attachments per application)**
- Harvest API: each application object has its own `attachments` array (`filename`, `url`, `type`, `created_at`). The endpoint `POST /v1/applications/{id}/attachments` posts "an attachment to an application by the application id." — [Greenhouse Harvest API docs](https://docs.greenhouse.io/harvest.html)
- API changelog (Sept 2020): the candidates endpoint now "includes attachments in each application specific to that application." Before that, the candidate record held "an aggregation of all attachments on all applications." — [Greenhouse Harvest API docs](https://docs.greenhouse.io/harvest.html)
- Every Greenhouse job-board posting has its own Resume/CV upload field, so a file is attached per posting. — [example Greenhouse posting (PandaDoc)](https://job-boards.greenhouse.io/pandadoc/jobs/7807538)
- Candidate side: MyGreenhouse is a single cross-employer candidate account, "One profile for every application." — [Greenhouse blog: Meet MyGreenhouse](https://www.greenhouse.com/blog/meet-mygreenhouse-a-new-kind-of-candidate-portal); [MyGreenhouse FAQ](https://support.greenhouse.io/hc/en-us/articles/43418495049499-MyGreenhouse-FAQ-for-Candidates)

**SAP SuccessFactors Recruiting (explicit: application snapshot)**
- KBA 2618812, symptom: recruiters are "still seeing the original resume, and not the resume that was updated by the candidate." Cause: when a recruiter first opens an application, the system saves a "Candidate Application Snapshot," and later profile changes do not carry over. Data flows only from the application to the candidate profile, never back. Once the candidate has applied, the application resume can only be changed inside that application, and only at stages that allow edits. — [SAP KBA 2618812](https://userapps.support.sap.com/sap/support/knowledge/en/2618812)
- KBA 2955689: when a draft application is saved, then the profile resume is updated, then the draft is submitted, the application keeps the old resume. SAP calls this expected. — [SAP KBA 2955689](https://userapps.support.sap.com/sap/support/knowledge/en/2955689)
- KBA 2967264: with resume parsing on, uploading a new resume to the profile prompts the candidate to keep or overwrite the current profile data. — [SAP KBA 2967264](https://userapps.support.sap.com/sap/support/knowledge/en/2967264)
- KBA 2872244: in Mobile Apply, the resume and cover letter fields come from the candidate profile. — [SAP KBA 2872244](https://userapps.support.sap.com/sap/support/knowledge/en/2872244)

**Workday Recruiting (employer FAQs: attachments lock per requisition)**
- Ohio State HR (a Workday tenant): "once you have applied for a specific job requisition, you cannot change the attachments you uploaded. New attachments can be added for each new job requisition you apply to." Candidates can reuse the last resume they loaded or upload a new one, which pre-populates the new application. — [Ohio State HR Applicant FAQ](https://hr.osu.edu/careers/faq/)
- A UAMS Workday FAQ says the same about reusing the last resume or uploading a new one. — [UAMS Workday FAQ (PDF)](https://hr.uams.edu/talent-management/wp-content/uploads/sites/7/2022/06/FAQs.pdf)
- Workday admin docs: recruiters can "Copy to Another Job Requisition." Workday does not copy the questionnaire to the new requisition, and copying personal info depends on a tenant setting. This implies each application on a requisition is its own object. — [Workday admin guide](https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/candidates/prospect-and-candidate-management/san1410477326985.html)
- Third-party guide: replacing a file in Candidate Home attachments "does not rewrite an application you already sent." — [CVder guide](https://cvder.app/guides/download-resume-from-workday/) (secondary)
- Recruiters at the same company can see all of a candidate's applications there (anecdotal). — [Blind thread](https://www.teamblind.com/post/in-workday-can-a-recruiter-see-how-many-job-postings-i-have-applied-for-lk2eicer)

**Oracle Taleo / Oracle Recruiting Cloud (partial: both levels exist)**
- Oracle has a support note on "candidate attachments from a general profile versus a job submission" (Taleo, 21A+). The body is login-gated. — [Oracle Doc ID 1614519.1](https://support.oracle.com/knowledge/Oracle%20Cloud/1614519_1.html)
- Another note covers identifying "the most recent flagged resume" when a candidate file has more than one resume attachment. When sharing a candidate, the recruiter can attach that most recent resume. — [Oracle Doc ID 1936423.1](https://support.oracle.com/knowledge/Oracle%20Cloud/1936423_1.html)
- Another note covers the impact of deleting a resume from a submission's attachments vs. from the general profile. — [Oracle Doc ID 2402348.1](https://support.oracle.com/knowledge/Oracle%20Cloud/2402348_1.html)

**iCIMS (structure documented, resume versioning not)**
- Each candidate should have only one Person profile. A "Recruiting Workflow profile" represents "the relationship between a Person profile and a specific Job profile." — [iCIMS: Person Profile](https://community.icims.com/articles/Knowledge/Introduction-to-the-Person-Profile); [iCIMS: Recruiting Workflow Profile](https://community.icims.com/articles/Knowledge/Introduction-to-the-Recruiting-Workflow-Profile)
- In the CRM, application data "automatically transfer[s] to their candidate profile". The candidate table shows a resume icon and a "Job Apps" column. — [iCIMS Nurture candidate profile](https://community.icims.com/articles/Knowledge/Introduction-to-the-Candidate-Profile-in-iCIMS-Nurture)

**Eightfold / Phenom**
- No vendor documentation found on resume versioning across applications. Microsoft's careers site runs on Eightfold (see Q2).

### Inferences
- Across vendors with explicit docs, the application-level copy is fixed at submission. A later upload doesn't retroactively change what was submitted for an earlier role, but it may become the "current" resume on the person record.
- Two systems (Oracle's "general profile vs job submission" and SAP's profile vs snapshot) keep both a person-level and an application-level resume. A recruiter could see the newer profile resume when viewing the candidate overall, and the older one when viewing the specific application. Lever's cumulative profile and iCIMS's Person profile follow a similar model.
- So the practical risk isn't that a later tailored resume overwrites an earlier application. It's that a recruiter reviewing the candidate as a whole can see several differing resumes.

### Gaps
- Workday's official product docs on attachment scoping weren't found in public pages. The evidence comes from employer FAQs and third-party guides.
- Oracle's notes are login-gated, so the default recruiter view (latest vs. per-submission) is unconfirmed.
- iCIMS, Eightfold, and Phenom: no public docs found on whether a re-upload replaces the resume shown on prior applications.
- Greenhouse UI behavior (whether the candidate profile header shows the latest resume across applications) is not documented beyond the API model.

## Q2. How do big tech portals (Google, Amazon, Meta, Microsoft) behave?

### Takeaway
Google is the clearest. Each application gets its own copy of the resume, frozen at submission, while the Careers Profile resume can be updated separately. Amazon's FAQ is reported to say "one resume per applicant" but advises tailoring per role. Microsoft moved to an Eightfold-powered portal in Nov 2025. No official info was found for Meta.

### Cited Findings
- **Google:** "a copy of the document, separate from the original, is attached to your application." "You can make changes to an application before you submit it, including loading a different resume, but you can't make changes after you submit." "You will still be able to update your information including adding a new resume in your Careers profile." Limit is 3 applications per rolling 30 days. Any change to a submitted application goes through the recruiter. — [Google Careers Help: Apply for a job](https://support.google.com/googlecareers/answer/6095391?hl=en)
- **Amazon:** The FAQ is reported (search extract) to say Amazon "only accept[s] one resume per applicant." — [Amazon.jobs FAQs](https://www.amazon.jobs/en/faqs). The direct fetch didn't show the answer text (the answers are in collapsed entries), so this quote is unverified.
- **Amazon:** The resume guidance is reported to say, "if you are applying to different positions within Amazon, it is recommended that you tweak your resume against each prospective job." — via search extract of [About Amazon: applying at Amazon, tips from recruiters](https://aboutamazon.com/news/workplace/applying-at-amazon-7-tips-from-recruiters) (not directly verified)
- **Amazon:** A forum user says an updated resume becomes "your current version." Whether it applies to earlier applications is unanswered in the thread. — [Fishbowl thread](https://www.fishbowlapp.com/post/is-it-okay-to-apply-to-many-jobs-at-amazon-100-or-does-it-look-bad-for-recruiters) (anecdotal)
- **Microsoft:** Applications go through apply.careers.microsoft.com, which third-party guides say is powered by Eightfold AI. Microsoft's site notice says previous application history was not carried over for accounts created before Nov 17, 2025, unless the candidate was already interviewing. — [ResumeGeni: How to apply to Microsoft](https://resumegeni.com/companies/microsoft/how-to-apply) (secondary)
- **Meta:** No official help page or credible report found on resume handling across multiple applications.

### Inferences
- Google's per-application copy plus updatable profile resume matches the vendor pattern in Q1. It's the closest documented analog for a large in-house portal like Apple's.
- Amazon's "one resume per applicant" wording (if accurate) suggests a profile-level resume. That conflicts in spirit with its own tailoring advice, unless the snapshot is taken per application.

### Gaps
- Amazon FAQ answer text couldn't be fetched directly.
- No Microsoft or Eightfold documentation on resume updates after submitting.
- Nothing found on Meta.

## Q3. Evidence about Apple's back-end recruiting system

### Takeaway
No primary source names Apple's ATS vendor. Third-party career sites say Apple uses a proprietary, in-house system integrated with jobs.apple.com. Apple's Sept 2025 "Product Manager – Recruiting Technology" postings show an internal team that builds recruiting tools and mention "ATS features and integrations," without naming a vendor.

### Cited Findings
- Apple posted "Product Manager - Recruiting Technology" roles (Austin, TX, and Seattle, WA, posted Sep 12, 2025, now closed). The role partners "with business and engineering teams" to design, build, and continuously improve tools for attracting, evaluating, and hiring talent. It references "ATS features and integrations," and a qualification mentions an "in-house recruiting product or process role." No vendor is named. — [AnitaB.org job board mirror](https://jobs.anitab.org/companies/apple/jobs/58726768-product-manager-recruiting-technology); [second listing](https://jobs.anitab.org/companies/apple/jobs/58726771-product-manager-recruiting-technology)
- Third-party sites describe Apple's system as "a custom-built applicant tracking system integrated into its careers portal," and as "a proprietary internal applicant tracking system — not Workday or Greenhouse." — [ResumeGeni: How to apply to Apple](https://resumegeni.com/companies/apple/how-to-apply); [LoopCV: Apple](https://www.loopcv.pro/ru/companies/apple) (secondary, unsourced)

### Inferences
- An in-house team building tools plus "ATS features and integrations" fits either a custom ATS or a heavily customized vendor core with in-house front ends. The evidence leans in-house, but nothing conclusive was found.
- Since Apple's back end isn't documented, the vendor patterns and Google's documented behavior are the best baseline. The likely model is a per-application copy fixed at submit, with a profile-level "current" resume that may be visible to recruiters viewing the whole candidate.

### Gaps
- No Apple engineering blog, official help page, or credible press report found on Apple's ATS or on how jobs.apple.com handles resumes across multiple submissions. Apple's own jobs.apple.com help/FAQ pages were not fetched in this pass. They are worth checking directly.

## Q4. General recruiter guidance on tailoring different resumes for multiple roles at the same company

### Takeaway
Practitioner consensus is to tailor per role, even within one company, and to track which version went where. Recruiters at large companies often handle different roles, and an untailored resume can read as a weak fit. Amazon's own guidance reportedly endorses tailoring per position. The main caution is consistency of facts across versions, since recruiters at the same company can see all of a candidate's applications.

### Cited Findings
- A recruiter-written piece: a recruiter who sees the same resume for "two vastly different positions at the same organization" may discard it. — [Artisan Talent: Ask a Recruiter](https://creative.artisantalent.com/ask-a-recruiter-new-resume-for-every-job)
- Use keywords from the listing and replace generic terms with role-specific ones. — [Task & Purpose](https://taskandpurpose.com/career/why-you-have-to-edit-your-resume-every-time-you-apply)
- Different roles at one company "usually have different recruiters," so applying to several is fine, but tailor each. A neighboring-skill emphasis (e.g., frontend on a backend application) can make a recruiter assume poor fit. Junior candidates may do better focusing on one area. — [Taro: applying to multiple positions at the same company](https://www.jointaro.com/question/4mWBOsRMouuH6HFFDM7p/applying-to-multiple-positions-at-the-same-company/)
- Tailoring is fine, but "you must remember which one you have sent to which company for which role." — [Boston.com Job Doc (Aug 2022)](https://www.boston.com/uncategorized/job-doc/2022/08/22/different-versions-of-a-resume-pattie-hunt-sinacole-shares-advice/)
- Amazon recommends tweaking the resume for each prospective job when applying to different positions within Amazon. — [About Amazon](https://aboutamazon.com/news/workplace/applying-at-amazon-7-tips-from-recruiters) (via search extract)
- Workday-tenant recruiters can see every role a candidate applied to at that company (anecdotal). — [Blind thread](https://www.teamblind.com/post/in-workday-can-a-recruiter-see-how-many-job-postings-i-have-applied-for-lk2eicer)

### Inferences
- Since applications are generally snapshotted, tailored resumes for different roles each stay attached to their own application. Tailoring changes which facts are emphasized, and differing facts across versions are the real risk when a recruiter sees all of them.

### Gaps
- No systematic study found on whether recruiters penalize candidates for visibly different resume versions at one company. The guidance is practitioner opinion.
