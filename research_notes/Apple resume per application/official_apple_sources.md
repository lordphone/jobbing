# Apple jobs.apple.com: how resumes work across multiple applications (official sources and portal behavior)

Research date: 2026-10-22. Method: Apple's public pages and privacy notice, plus the public front end of jobs.apple.com (signed-out HTML of the `/en-us/search` and `/en-us/details/...` pages, and the public bundle `https://jobs.apple.com/static/jobsite.main.6f4557d0431a06ce7e9e.js`, current on 2026-10-22). I did not sign in, create an account, or call any authenticated endpoint. A signed-out GET to `/api/v1/translations` returned "User Unauthorized", so some UI strings (the application-limit and withdraw wording) are known only by their key names. Their text is not available.

## Q1. What do Apple's official pages, privacy notice, and portal UI text say about resumes, profiles, editing, and withdrawing?

### Takeaway
Apple has no public help or FAQ page on this. `jobs.apple.com/en-us/faq` redirects to Apple ID sign-in. The portal's own UI text is profile-centric: an upload goes into "your profile", and the user picks either "Use my new resume to update my current profile" or "Use my existing Apple profile details." "Your Roles" also has a separate per-role "Resubmit Resume" action and a "Withdraw" action. The Talent Privacy Policy says you can update your data "by accessing your Profile on jobs.apple.com."

### Cited Findings
- `https://jobs.apple.com/en-us/faq` returns a 302 to `idmsa.apple.com/IDMSWebAuth/signin`. There is no public FAQ or help page. — [jobs.apple.com/en-us/faq](https://jobs.apple.com/en-us/faq)
- Signed-out search pages say "Explore all United States jobs at Apple. Create a profile and apply today." Each job card has a "Submit Resume" button, so applying is labeled as submitting a resume to a role. — [jobs.apple.com/en-us/search](https://jobs.apple.com/en-us/search)
- The profile navigation embedded in the page has: Your Information (`/app/en-us/profile/info`), Your Roles (`/profile/roles`), Tasks (`/profile/tasks`), Saved Searches (`/profile/savedsearch`), and Your Application (`/profile/myapplication`). — [jobs.apple.com/en-us/search](https://jobs.apple.com/en-us/search) (hydration data)
- UI strings embedded in the public page HTML (signed out), quoted exactly — [jobs.apple.com/en-us/search](https://jobs.apple.com/en-us/search); [job details page](https://jobs.apple.com/en-us/details/200691025-0836/software-engineer-find-my)
  - `jobsite.common.resumeDescription`: "Please submit your resume. It will help us understand which teams most closely match your skills and interests. Share your resume in any of the following formats: PDF, Microsoft Word, Pages, RTF, or TXT."
  - `jobsite.common.fileSizeError`: "The maximum file size is 2 MB."
  - Apply-flow choices: "Use my new resume to update my current profile." / "Use my new resume to update my profile." / "Use my existing Apple profile details." / "Use LinkedIn to update my current profile." / "I'll fill in my profile manually."
  - `jobsite.common.fileUploadBanner`: "Your resume details are being processed to add to your profile. Once it's ready, we will ask you to review it."
  - `jobsite.common.resumeParsingContent`: "Your resume has been successfully uploaded. Please review, edit, and confirm the details. Your resume will then be added to your profile."
  - `jobsite.common.resumeUploaded`: "Uploaded: {date}". `jobsite.common.yourResume`: "Your Resume". There are also "Attach Resume", "Text Resume", and "Copy and paste your resume here."
  - Your Roles: `jobsite.profile.yourRoles.submitresume` "Submit Resume", `...resubmitresume` "Resubmit Resume", `...submittedresume` "Submitted", `jobsite.common.submittedDate` "Submitted on {date}".
  - `jobsite.search.submittedHoverMessage`: "You've applied for this role and will be considered for all locations where it's available."
  - `jobsite.common.roleMessage1`: "See the roles you've marked as favorites, as well as any submissions you've made."
  - `jobsite.search.searchLimitError`: "Only 10 searches can be saved in your profile." This is the only numeric limit in the public text.
  - `jobsite.common.internalProfileUpdateInfoMessage` (internal-employee mode): "The information below is provided from your Apple Workday Profile or reflects your latest updates to this page."
- The bundle has i18n keys for withdrawing whose text is not public: `jobsite.profile.yourRoles.withdraw`, `withdrawConfirmTitle`, `withdrawConfirmForNonMRP`, `withdrawConfirmForImmigrationPipe`, `withdrawSuccess`, `withdrawn`, and `jobsite.common.sureWantToWithdraw`. A Withdraw link renders only when the role has `canWithdraw` set and its type is not "ARCHIVED". — [jobsite.main JS bundle](https://jobs.apple.com/static/jobsite.main.6f4557d0431a06ce7e9e.js)
- Apple Talent Privacy Policy (Canada version; the page shows no effective date, only "Copyright © 2025"):
  - "At any time, you may rectify or update your Personal Data by accessing your Profile on jobs.apple.com."
  - Apple uses application data "to process your application for other open positions within Apple."
  - Data "will be retained for consideration for other similar positions."
  - For US candidates: "we retain US candidate data for three years."
  - Apple may remove a profile "within Apple's applicant tracking system."
  - Requests to access or delete data go to dpo@apple.com.
  - Source: [Apple Talent Privacy Policy (CA)](https://www.apple.com/careers/ca/talent_privacy.html). Near-identical regional copies exist, e.g. [IE](https://www.apple.com/careers/ie/talent_privacy.html) and [AU](https://www.apple.com/careers/au/talent_privacy.html).
- Community evidence (not official):
  - An Oct 16, 2024 Blind post says the Profile Information section shows only the most recently submitted resume and cover letter. The poster asked whether recruiters see the per-job document or the profile one. It was unresolved: a poll was split and no authoritative answer was given. — [Blind](https://www.teamblind.com/post/apple-job-portal-resume-for-different-applications-v8rxfhe6)
  - An Aug 2021 Apple Community thread: the user found no way to withdraw. The only reply came from a non-Apple user. — [Apple Community 253043432](https://discussions.apple.com/thread/253043432)

### Inferences
- In the UI, the profile holds one "current" resume (one "Your Resume" plus "Uploaded: {date}"). Uploading during an application updates the profile, which matches the Blind report.
- Withdrawal exists today as a per-role action, but only for eligible roles (`canWithdraw`). The 2021 report of no withdraw option may be out of date, or may apply to roles where `canWithdraw` is false.

### Gaps
- Apple has no public statement on whether a recruiter sees the resume attached at submission or the latest profile resume.
- The text of the withdraw-confirmation strings is not public.

## Q2. Does the public front end show how applications and resume attachments are modeled?

### Takeaway
Yes, and it points to a per-application reference to a specific file. The apply call (`PUT /api/v1/talent/:talentId/applyJob`) sends a `resume` object with that moment's `fileId`, `pdfFileId`, `bucketId`, and `pdfBucketId` for the position. A separate "Resubmit Resume" call (`PUT /api/v1/talent/:talentId/submit-resume`) pushes the current resume to an already-submitted role. That call would be unnecessary if a profile upload updated every application automatically. The profile, meanwhile, holds one current resume.

### Cited Findings (all from the [public main JS bundle](https://jobs.apple.com/static/jobsite.main.6f4557d0431a06ce7e9e.js), fetched 2026-10-22)
- API routes, under base `/api/v1`, related to resumes and applications:
  - `talent/:talentId/applyJob` (apply)
  - `talent/:talentId/submit-resume` (resubmit)
  - `talent/:talentId/file/uploadFile`, `file/:fileId/bucket/:bucketId` (download), `file/:fileId` (delete), `file/:fileId/type` (set category)
  - `talent/:talentId/fileMetaData`, `resumelastaction`
  - `getParsedResume`, `parsedResumeSnapshot/review`, `text/parse/:parseRequired`, `discardFileUpload`, `reprocessFileExtraction`
  - `talent/:talentId/roles`, `roles/count`, `roles/by-ids`; `roles/:roleId` (PUT, which is withdraw)
  - `talent/:talentId/application[/:applicationId[/:action]]` ("Your Application")
  - `talent/:talentId/profile/update[/:section]`; `tasks`, `tasks/:taskId/complete`
- The apply payload builds a per-role object: `{positionID, location, submitted, pipelineType, resume:{pdfFileId, bucketId, pdfBucketId, fileId}}`. The `fileId` values come from the talent's current `resume` state (default `{fileId:"", name:"", createdTime:""}`). It is sent along with the profile fields (contact, addresses, links, self-disclosures, privacyPolicy, and `profileUpdateSelection`).
- The resubmit flow calls `submit-resume` with `{roles:{positionID}, triggerType}`. The trigger types are `TALENT_UPDATE_RESUME_WITHOUT_PROFILE`, `TALENT_UPDATE_RESUME_WITH_PROFILE`, `TALENT_SELF_SUBMIT`, and `TALENT_SELF_SUBMIT_WITH_INVITE_TO_APPLY`.
- The Tasks system has a `RESUME_REQUEST` task type, with toast key `jobsite.tasks.resumeUpdatedToastMessage`. It sits alongside `APPLY_REQUEST` ("invite to apply") and `QUESTIONNAIRE_REQUEST`. This suggests recruiters can ask a candidate for an updated resume for a role.
- Role records carry `submitted`, `resubmitted`, `enableResubmit`, `withdrawn`, `withdrawnDate`, `canWithdraw`, `excludedFromCap`, `type` (ACTIVE / ARCHIVED / FAVORITE), `managed`, and `pipelineType`.
- Resume parsing: a profile resume carries `englishResume`, `dataConsent`, `extractionStatus`, and `parsingStatus`. Parsed data is reviewed ("parsedResumeSnapshot") and merged into the structured profile.

### Inferences
- Each submission is recorded with the file ID(s) of the resume that was current when it was submitted, like a snapshot by reference. A later upload changes the profile's "Your Resume" but does not appear to rewrite older submissions. "Resubmit Resume" (or a recruiter's RESUME_REQUEST task) is how a newer resume gets attached to an existing role.
- Caveat: recruiters may also see the talent's profile, which includes the latest resume and parsed fields, on the back end. The front end cannot show what the recruiter view displays. Whether old files survive a new upload is also not visible. A `deleteFile` endpoint exists, but I could not see when it is called on replacement.
- Practical implication: tailor the resume before each submission. Assume the latest upload also becomes the profile default that recruiters may browse.

### Gaps
- What the recruiter-side ATS shows (the per-submission file vs. the profile file) cannot be seen from the public front end.
- Whether uploading a new resume deletes the previous file object.

## Q3. Does Apple state any application limit or waiting period to reapply?

### Takeaway
Apple publishes no number and no waiting period. The portal code does enforce a per-candidate submission cap: server error code 4001 includes a `submissionStatus` with `limit` and `limitReached`, plus "about to reach" and "threshold reached" warnings. Withdrawing a role appears to be the way to free a slot. I found no reapply waiting period in any official source.

### Cited Findings
- Apply flow: if the server returns `errorCode 4001`, the UI shows `jobsite.profile.limitReachedLink` with `{submissionLimit: submissionStatus.limit}` and a link to `/app/<locale>/profile/roles`. Before applying, it checks `submissionStatus.limitReached` and redirects to `...?showSubmissionLimitAlert=true` (or `locationPicker?limitReached=true` for managed-pipeline / retail roles). Other related keys: `jobsite.profile.limitAboutToReach`, `jobsite.profile.limitReached`, `jobsite.common.limitReachedAlertVO`, `jobsite.profile.yourRoles.thresholdReached`. The job flag `talentLimitDetails.limitReached` feeds `nonMRPApplicationLimitReached`. — [jobsite.main JS bundle](https://jobs.apple.com/static/jobsite.main.6f4557d0431a06ce7e9e.js)
- Roles can be `excludedFromCap`. The withdraw dialog chooses between `withdrawConfirmForNonMRP` and `withdrawConfirmForImmigrationPipe`. "Resubmit" on archived or favorite roles is disabled when the limit is reached and the role is not excluded from the cap. — [same bundle](https://jobs.apple.com/static/jobsite.main.6f4557d0431a06ce7e9e.js)
- The only number in public text is the 10 saved searches limit. — [jobs.apple.com/en-us/search](https://jobs.apple.com/en-us/search)
- Community (not official): a commenter said Apple doesn't appear to have time limits on reapplying. — [Apple Community 8062125](https://discussions.apple.com/thread/8062125)
- Community (not official): a user who withdrew by mistake reported being unable to reapply to that role. — [Apple Community 256228423](https://discussions.apple.com/thread/256228423)

### Inferences
- The cap seems to count active submissions to non-managed (corporate, "non-MRP") roles. Retail and managed-pipeline roles, and some roles marked `excludedFromCap`, appear to be handled separately. "MRP" probably means managed or retail pipeline; I did not confirm this. The actual number is set on the server and shown only to signed-in users.
- Withdrawing likely frees a slot, but it may block reapplying to that same role.

### Gaps
- The numeric cap and its exact wording. The text is behind `/api/v1/translations`, which requires auth. A Glassdoor community thread on Apple limits returned 403.
- Whether the cap is a rolling window (e.g. per month) or counts concurrent active applications.

## Q4. What ATS or back end does Apple use for jobs.apple.com?

### Takeaway
The candidate site is an in-house React app ("jobsite") with its own `/api/v1/talent/...` API and Apple ID (IDMS) sign-in. It is not a Workday, Taleo, SuccessFactors, or Oracle hosted career site. Workday is Apple's internal HR system: internal-employee mode pre-fills from an "Apple Workday Profile." Apple does not name its recruiter-side ATS vendor anywhere public. The privacy policy only says "Apple's applicant tracking system."

### Cited Findings
- Bundles are served from `jobs.apple.com/static/jobsite.*.js`. Sign-in goes through `idmsa.apple.com/IDMSWebAuth` (Apple ID). The API base is `/api/v1`, with Apple-specific routes such as `erp/createReferral`, `erp/applestoreroles`, and `talent/:talentId/...`. There are no Workday, Taleo, or SuccessFactors domains in the public front end. — [jobs.apple.com/en-us/search](https://jobs.apple.com/en-us/search); [jobsite.main JS bundle](https://jobs.apple.com/static/jobsite.main.6f4557d0431a06ce7e9e.js)
- Work-history entries carry a `workdayData` field. Internal users see "provided from your Apple Workday Profile." — [same bundle](https://jobs.apple.com/static/jobsite.main.6f4557d0431a06ce7e9e.js); [search page HTML](https://jobs.apple.com/en-us/search)
- The privacy policy mentions "Apple's applicant tracking system" without naming a vendor. — [Apple Talent Privacy Policy (CA)](https://www.apple.com/careers/ca/talent_privacy.html)
- Third-party blogs disagree: some say it is a proprietary or custom ATS, one says Workday. Neither side cites Apple. — [jobmentis](https://www.jobmentis.com/en/guide/proprietary-ats); [resumegeni](https://resumegeni.com/blog/how-to-get-hired-at-apple-2026)

### Inferences
- Resume-handling behavior is Apple's own design, not a vendor default. Vendor documentation (e.g. Workday's "resume per application" behavior) should not be assumed to apply.

### Gaps
- I found no Apple job posting describing the team that builds the recruiting systems. The recruiter-side system could still be in-house, or a vendor behind the in-house front end.
- I did not check web.archive.org copies of older Apple help pages. No public help page exists today to compare against.
