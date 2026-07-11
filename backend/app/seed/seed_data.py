"""
Seed script — populates the database with 8 realistic meetings.
Each meeting includes participants, transcript lines, summary, key topics, and action items.
Runs automatically on first startup if the meetings table is empty.
"""

from datetime import datetime, timedelta
from sqlalchemy.orm import Session

from app.models import Meeting, Participant, TranscriptLine, Summary, KeyTopic, ActionItem


# Audio placeholder files (3 clips of varying lengths reused across meetings)
AUDIO_FILES = [
    "/audio/meeting-short.mp3",     # ~15 min meetings
    "/audio/meeting-medium.mp3",    # ~30 min meetings
    "/audio/meeting-long.mp3",      # ~45+ min meetings
]

# Shared participant pool
PARTICIPANTS_DATA = [
    {"name": "Sarah Chen", "email": "sarah.chen@company.com"},
    {"name": "Marcus Johnson", "email": "marcus.j@company.com"},
    {"name": "Priya Patel", "email": "priya.p@company.com"},
    {"name": "David Kim", "email": "david.kim@company.com"},
    {"name": "Elena Rodriguez", "email": "elena.r@company.com"},
    {"name": "James Wright", "email": "james.w@company.com"},
    {"name": "Aisha Thompson", "email": "aisha.t@company.com"},
    {"name": "Ryan Cooper", "email": "ryan.c@company.com"},
    {"name": "Lisa Zhang", "email": "lisa.z@company.com"},
    {"name": "Tom Baker", "email": "tom.b@company.com"},
]


MEETINGS_DATA = [
    # Meeting 1: Sprint Planning
    {
        "title": "Sprint 24 Planning — Q3 Features",
        "date": datetime.now() - timedelta(hours=3),
        "duration_seconds": 2700,  # 45 min
        "audio_url": AUDIO_FILES[2],
        "participants": ["Sarah Chen", "Marcus Johnson", "Priya Patel", "David Kim"],
        "summary": "The team reviewed the backlog for Sprint 24 focusing on Q3 feature delivery. Sarah outlined three key epics: the new analytics dashboard, notification system overhaul, and API rate limiting improvements. Marcus raised concerns about capacity given two team members being on vacation next week. The team agreed to commit to 34 story points, down from the usual 42, and to prioritize the analytics dashboard since it blocks the sales team's quarterly demo. Priya volunteered to lead the notification epic and will draft a technical design document by Wednesday. David flagged a dependency on the platform team's new auth service that could delay the API work.",
        "key_topics": [
            {"title": "Sprint capacity and velocity", "timestamp_ref": 15.0},
            {"title": "Analytics dashboard epic", "timestamp_ref": 120.0},
            {"title": "Notification system redesign", "timestamp_ref": 340.0},
            {"title": "API rate limiting improvements", "timestamp_ref": 580.0},
            {"title": "Cross-team dependencies", "timestamp_ref": 750.0},
        ],
        "action_items": [
            {"text": "Draft technical design for notification system overhaul", "assignee": "Priya Patel", "is_complete": False},
            {"text": "Set up meeting with platform team re: auth service dependency", "assignee": "David Kim", "is_complete": True},
            {"text": "Create Jira epics for all three Sprint 24 workstreams", "assignee": "Sarah Chen", "is_complete": True},
            {"text": "Review and estimate analytics dashboard user stories", "assignee": "Marcus Johnson", "is_complete": False},
            {"text": "Update sprint board with adjusted capacity (34 pts)", "assignee": "Sarah Chen", "is_complete": True},
        ],
        "transcript": [
            ("Sarah Chen", 0.0, 8.5, "Good morning everyone. Let's jump into sprint planning for Sprint 24. We've got a lot to cover today."),
            ("Sarah Chen", 8.5, 18.0, "First, let me share the screen with our backlog. As you can see, we have three main epics that product wants us to tackle this quarter."),
            ("Marcus Johnson", 18.0, 28.5, "Before we dive in, I want to flag that both Jen and Alex are going to be on PTO next week. That's going to impact our capacity pretty significantly."),
            ("Sarah Chen", 28.5, 38.0, "Good point. Let's factor that in. Our typical velocity is about 42 points. With two people out, I'd say we should aim for around 34."),
            ("Priya Patel", 38.0, 48.0, "That sounds reasonable. What are the priorities? Because if we're cutting scope, we need to be smart about what we commit to."),
            ("Sarah Chen", 48.0, 65.0, "Absolutely. So the three epics are: the new analytics dashboard, the notification system overhaul, and API rate limiting improvements. Product has ranked them in that order."),
            ("David Kim", 65.0, 80.0, "The analytics dashboard is the one that Rajesh has been pushing hard for, right? I think the sales team needs it for their quarterly demo."),
            ("Sarah Chen", 80.0, 95.0, "Exactly. So that one is non-negotiable for this sprint. Let's start there. Marcus, can you walk us through the user stories?"),
            ("Marcus Johnson", 95.0, 120.0, "Sure. So we have five stories for the analytics dashboard. The main one is the data visualization component — that's estimated at 8 points. Then we have the date range picker, the export functionality, the real-time data refresh, and the dashboard layout itself."),
            ("Marcus Johnson", 120.0, 142.0, "The date range picker and export are both 3 points each. Real-time refresh is a 5, and the layout is a 3. So the whole epic is 22 points."),
            ("Priya Patel", 142.0, 160.0, "22 points for one epic? That leaves us only 12 for the other two. I don't think we can fit the notification system in that."),
            ("Sarah Chen", 160.0, 180.0, "You're right. Let's discuss the notification system. Priya, you've been thinking about the technical approach. What's the minimum we could ship?"),
            ("Priya Patel", 180.0, 210.0, "I think we could break it into phases. Phase one would be the backend infrastructure — the event bus, the notification templates, and the delivery service. That's probably 13 points. Phase two, the UI components, could be pushed to Sprint 25."),
            ("David Kim", 210.0, 235.0, "That makes sense. But I should mention — for the API rate limiting, we have a dependency on the platform team's new auth service. I talked to their tech lead last week and they said it wouldn't be ready until mid-sprint."),
            ("Sarah Chen", 235.0, 255.0, "That's a blocker. David, can you schedule a sync with them to get a firmer timeline? We might need to descope that entirely for this sprint."),
            ("David Kim", 255.0, 268.0, "Will do. I'll set something up for this week."),
            ("Marcus Johnson", 268.0, 290.0, "So if I'm tracking this right, we're looking at 22 points for analytics plus the first phase of notifications at 13 points. That's 35, which is just over our adjusted capacity."),
            ("Priya Patel", 290.0, 308.0, "We could trim one story from the analytics epic. The real-time data refresh is nice to have but the dashboard works without it. That brings us down to 30 points, well within capacity."),
            ("Sarah Chen", 308.0, 328.0, "I like that approach. Let's do 17 points for analytics without real-time refresh, and 13 for the notification backend. David, you can work on a spike for the API rate limiting while we wait on the platform team."),
            ("David Kim", 328.0, 345.0, "Works for me. The spike would help us estimate the work better for Sprint 25 anyway."),
            ("Sarah Chen", 345.0, 365.0, "Perfect. Let me summarize our commitments. Analytics dashboard minus real-time refresh: 17 points. Notification system phase one backend: 13 points. API rate limiting spike: unpointed. Total: 30 story points."),
            ("Marcus Johnson", 365.0, 380.0, "One more thing — should we allocate any buffer for bug fixes? We had three critical bugs roll over from last sprint."),
            ("Sarah Chen", 380.0, 400.0, "Good call. Let's reserve 4 points for bug fixes, bringing our total commitment to 34. That uses our full adjusted capacity. Everyone good with this plan?"),
            ("Priya Patel", 400.0, 412.0, "Sounds good to me. I'll start on the technical design doc for the notification system today and have it ready for review by Wednesday."),
            ("David Kim", 412.0, 422.0, "I'm aligned. I'll get that platform team meeting scheduled today."),
            ("Marcus Johnson", 422.0, 435.0, "All good from my side. I'll review the analytics stories and make sure the estimates are solid before we start."),
            ("Sarah Chen", 435.0, 450.0, "Great. I'll update the sprint board and create the Jira epics. Let's reconvene at standup tomorrow to confirm everything is in order. Thanks everyone!"),
        ],
    },
    # Meeting 2: Design Review
    {
        "title": "Design Review — Mobile App Redesign",
        "date": datetime.now() - timedelta(days=1, hours=2),
        "duration_seconds": 1800,  # 30 min
        "audio_url": AUDIO_FILES[1],
        "participants": ["Elena Rodriguez", "Sarah Chen", "Lisa Zhang"],
        "summary": "Elena presented the latest mockups for the mobile app redesign, focusing on the onboarding flow, home screen, and navigation patterns. The team discussed simplifying the onboarding from five screens to three by combining the profile setup and preferences steps. Lisa raised accessibility concerns about the new color contrast ratios and offered to run an audit. Sarah requested that the design system documentation be updated before handoff to engineering. The team agreed to proceed with the simplified onboarding and schedule a follow-up review after Lisa's accessibility audit is complete.",
        "key_topics": [
            {"title": "Onboarding flow simplification", "timestamp_ref": 30.0},
            {"title": "Home screen layout options", "timestamp_ref": 180.0},
            {"title": "Navigation pattern changes", "timestamp_ref": 380.0},
            {"title": "Accessibility audit", "timestamp_ref": 520.0},
        ],
        "action_items": [
            {"text": "Simplify onboarding flow from 5 screens to 3", "assignee": "Elena Rodriguez", "is_complete": False},
            {"text": "Run accessibility audit on new color palette", "assignee": "Lisa Zhang", "is_complete": False},
            {"text": "Update design system documentation before eng handoff", "assignee": "Elena Rodriguez", "is_complete": False},
            {"text": "Schedule follow-up design review post-audit", "assignee": "Sarah Chen", "is_complete": True},
        ],
        "transcript": [
            ("Elena Rodriguez", 0.0, 12.0, "Thanks for joining. I've got the latest mockups ready to share. We've been working on three key areas: the onboarding flow, the home screen, and the navigation."),
            ("Elena Rodriguez", 12.0, 28.0, "Let me start with onboarding. Currently we have five screens: welcome, account creation, profile setup, preferences, and a tutorial. User testing showed that people are dropping off at screen three."),
            ("Sarah Chen", 28.0, 42.0, "That's a significant drop-off. What's the completion rate from screen one to five right now?"),
            ("Elena Rodriguez", 42.0, 55.0, "Only 62 percent. We're losing almost 40 percent of new users before they even see the main app. My proposal is to combine profile setup and preferences into a single screen."),
            ("Lisa Zhang", 55.0, 70.0, "That makes sense from a UX perspective. But won't that single screen feel overwhelming if we're asking for too much information at once?"),
            ("Elena Rodriguez", 70.0, 90.0, "Great question. I've designed it as a progressive disclosure pattern. The mandatory fields are visible upfront, and optional preferences are behind an expandable section. Here, let me show you the mockup."),
            ("Sarah Chen", 90.0, 108.0, "I like this approach. The progressive disclosure keeps it clean. What about the tutorial screen? Can that be replaced with contextual tooltips once they're in the app?"),
            ("Elena Rodriguez", 108.0, 125.0, "Exactly what I was thinking. We replace the dedicated tutorial with first-use tooltips on the home screen. That gets us down to three onboarding screens total: welcome, sign up, and the combined profile-preferences screen."),
            ("Lisa Zhang", 125.0, 145.0, "Moving on to the home screen — I notice you've changed the layout from a card-based grid to a feed-style list. What drove that decision?"),
            ("Elena Rodriguez", 145.0, 170.0, "Two things. First, our analytics show that users primarily interact with the most recent items, which a feed serves better. Second, the card grid was causing performance issues on lower-end devices because of all the images loading simultaneously."),
            ("Sarah Chen", 170.0, 188.0, "The feed layout is cleaner. But I want to make sure we're not losing the at-a-glance scanability that the card grid provided. Can we keep the cards for the top three pinned items?"),
            ("Elena Rodriguez", 188.0, 205.0, "Absolutely. I actually have a variant that does exactly that — three horizontal pinned cards at the top, then the feed below. Let me pull that up."),
            ("Lisa Zhang", 205.0, 225.0, "This hybrid approach works well. One concern though — I've been looking at the new color palette and some of the contrast ratios seem borderline for WCAG AA compliance."),
            ("Elena Rodriguez", 225.0, 240.0, "Which elements specifically? I thought we tested the primary colors."),
            ("Lisa Zhang", 240.0, 260.0, "The muted text on the light gray backgrounds. The secondary text color is 4.2 to 1 and WCAG AA requires 4.5 to 1 for small text. It's close but technically non-compliant."),
            ("Sarah Chen", 260.0, 278.0, "Accessibility is non-negotiable for us. Lisa, could you run a full audit and flag all the problematic areas?"),
            ("Lisa Zhang", 278.0, 292.0, "Sure. I can have that done by end of week. I'll use our standard audit checklist and provide specific hex values for any colors that need adjustment."),
            ("Elena Rodriguez", 292.0, 310.0, "That would be really helpful. I'll adjust the palette based on your findings. It should be a minor tweak — we can probably just darken the secondary text color by one or two steps."),
            ("Sarah Chen", 310.0, 330.0, "Good. Before we wrap up — Elena, I want to make sure the design system documentation is updated before we hand anything off to engineering. Last time there were inconsistencies between the Figma files and the docs."),
            ("Elena Rodriguez", 330.0, 348.0, "Point taken. I'll update the docs in parallel with the accessibility fixes. Everything will be in sync before the handoff."),
            ("Sarah Chen", 348.0, 365.0, "Perfect. Let's schedule a follow-up review after Lisa's audit is done. I'll send a calendar invite for next Thursday. Thanks everyone, great progress."),
        ],
    },
    # Meeting 3: Client Onboarding
    {
        "title": "Client Onboarding — Nexus Healthcare",
        "date": datetime.now() - timedelta(days=2, hours=5),
        "duration_seconds": 2100,  # 35 min
        "audio_url": AUDIO_FILES[1],
        "participants": ["James Wright", "Aisha Thompson", "Ryan Cooper"],
        "summary": "The team discussed the onboarding plan for Nexus Healthcare, a new enterprise client signing a three-year contract. James outlined the implementation timeline: data migration in weeks one through two, platform configuration in weeks three through four, and user training in weeks five through six. Aisha highlighted the need for HIPAA compliance documentation and suggested involving the legal team early. Ryan committed to setting up the staging environment by Friday. The team identified a risk around the client's legacy data format requiring custom ETL scripts.",
        "key_topics": [
            {"title": "Implementation timeline overview", "timestamp_ref": 20.0},
            {"title": "HIPAA compliance requirements", "timestamp_ref": 180.0},
            {"title": "Data migration challenges", "timestamp_ref": 350.0},
            {"title": "Training plan and resources", "timestamp_ref": 500.0},
        ],
        "action_items": [
            {"text": "Set up staging environment for Nexus Healthcare", "assignee": "Ryan Cooper", "is_complete": False},
            {"text": "Prepare HIPAA compliance documentation package", "assignee": "Aisha Thompson", "is_complete": False},
            {"text": "Write custom ETL scripts for legacy data migration", "assignee": "Ryan Cooper", "is_complete": False},
            {"text": "Draft training curriculum for Nexus Healthcare team", "assignee": "James Wright", "is_complete": True},
            {"text": "Schedule kickoff call with Nexus Healthcare stakeholders", "assignee": "James Wright", "is_complete": True},
            {"text": "Loop in legal team for compliance review", "assignee": "Aisha Thompson", "is_complete": True},
        ],
        "transcript": [
            ("James Wright", 0.0, 14.0, "Let's go through the onboarding plan for Nexus Healthcare. They signed the three-year enterprise contract last week and they're eager to get started."),
            ("James Wright", 14.0, 30.0, "I've drafted a six-week implementation timeline. Weeks one and two are data migration. Weeks three and four are platform configuration. Weeks five and six are user training and go-live support."),
            ("Aisha Thompson", 30.0, 48.0, "That timeline looks aggressive but doable. My main concern is the compliance angle. Nexus is a healthcare company, so we need to make sure everything is HIPAA compliant from day one."),
            ("Ryan Cooper", 48.0, 62.0, "Good point. Have we gotten their BAA signed yet? We can't start moving any patient data until that's in place."),
            ("James Wright", 62.0, 78.0, "The BAA is in legal review right now. I expect it back by Wednesday. In the meantime, we can start setting up the staging environment with synthetic data."),
            ("Ryan Cooper", 78.0, 95.0, "I can have the staging environment ready by Friday. I'll base it on our healthcare template and configure the role-based access controls."),
            ("Aisha Thompson", 95.0, 115.0, "Perfect. I'll start pulling together the compliance documentation package. That includes our SOC 2 report, the data processing agreement, and the security architecture overview."),
            ("James Wright", 115.0, 135.0, "Excellent. Now, the tricky part — their data migration. Ryan, you looked at the sample data they sent over. What's the situation?"),
            ("Ryan Cooper", 135.0, 162.0, "It's not great, honestly. They're running a legacy system from 2015 that exports in a proprietary XML format. We'll need custom ETL scripts to transform it into our standard schema. I estimate about three days of development work."),
            ("Aisha Thompson", 162.0, 180.0, "Can we parallelize that? Have one person writing the ETL scripts while another sets up the staging environment?"),
            ("Ryan Cooper", 180.0, 195.0, "Yes, that's the plan. I'll handle the staging setup this week and start on the ETL scripts next Monday. I might pull in one of the junior devs to help with the data validation."),
            ("James Wright", 195.0, 215.0, "Sounds good. For the training piece, I've drafted a curriculum based on what we used for our last healthcare client. It covers the admin panel, reporting, and day-to-day user workflows."),
            ("Aisha Thompson", 215.0, 235.0, "Make sure to include a section on data privacy best practices. Healthcare clients always have questions about that, and it builds trust."),
            ("James Wright", 235.0, 250.0, "Great suggestion. I'll add that module. I also want to schedule the kickoff call with their stakeholders this week — get everyone aligned on expectations and milestones."),
            ("Ryan Cooper", 250.0, 268.0, "One more thing — should we involve our legal team in the kickoff? Given the HIPAA requirements, it might be good to have them address any compliance questions upfront."),
            ("Aisha Thompson", 268.0, 285.0, "Definitely. I'll reach out to legal and get someone from their team on the kickoff call. Better to address those questions early than have them slow down the implementation later."),
            ("James Wright", 285.0, 305.0, "Agreed. Let me summarize the next steps. Ryan sets up staging by Friday, Aisha prepares compliance docs and loops in legal, and I'll draft the training curriculum and schedule the kickoff call. We'll reconvene next Monday to check progress."),
            ("Ryan Cooper", 305.0, 315.0, "Sounds like a plan. I'll send a Slack update once the staging environment is live."),
            ("Aisha Thompson", 315.0, 325.0, "Same here. I'll have the compliance package drafted by Thursday for internal review."),
            ("James Wright", 325.0, 340.0, "Perfect. Thanks team. Let's make this onboarding our smoothest one yet."),
        ],
    },
    # Meeting 4: One-on-One
    {
        "title": "1:1 — Sarah & Marcus Weekly Sync",
        "date": datetime.now() - timedelta(days=3),
        "duration_seconds": 900,  # 15 min
        "audio_url": AUDIO_FILES[0],
        "participants": ["Sarah Chen", "Marcus Johnson"],
        "summary": "Sarah and Marcus had their weekly one-on-one covering three topics: Marcus's progress on the analytics dashboard, his interest in taking on more technical leadership, and the upcoming team offsite. Marcus reported being on track with the dashboard work but expressed frustration with unclear requirements from the product team. Sarah offered to facilitate a requirements clarification session. They also discussed Marcus's goal of transitioning into a tech lead role, with Sarah suggesting he start by leading the next sprint retrospective and mentoring a junior developer.",
        "key_topics": [
            {"title": "Analytics dashboard progress", "timestamp_ref": 10.0},
            {"title": "Product requirements clarification", "timestamp_ref": 120.0},
            {"title": "Career growth — tech lead path", "timestamp_ref": 280.0},
        ],
        "action_items": [
            {"text": "Schedule requirements clarification session with product team", "assignee": "Sarah Chen", "is_complete": False},
            {"text": "Prepare to lead Sprint 25 retrospective", "assignee": "Marcus Johnson", "is_complete": False},
            {"text": "Start mentoring junior dev (Alex) on frontend patterns", "assignee": "Marcus Johnson", "is_complete": False},
        ],
        "transcript": [
            ("Sarah Chen", 0.0, 8.0, "Hey Marcus, thanks for hopping on. How's the week going? How are you feeling about the analytics dashboard work?"),
            ("Marcus Johnson", 8.0, 25.0, "It's going okay. I've got the main data visualization component about 70 percent done. The charting library integration went smoother than I expected, which is nice."),
            ("Sarah Chen", 25.0, 38.0, "That's great progress. Any blockers or concerns I should know about?"),
            ("Marcus Johnson", 38.0, 60.0, "Honestly, yes. The requirements for the date range picker are still fuzzy. Product said they want 'flexible date filtering' but I need specifics. Are we talking preset ranges, custom ranges, comparison periods? It makes a big difference architecturally."),
            ("Sarah Chen", 60.0, 78.0, "I hear you. That's frustrating when you're trying to build something solid and the spec keeps shifting. Let me set up a meeting with the product team so we can nail this down."),
            ("Marcus Johnson", 78.0, 92.0, "That would be really helpful. I don't want to build it twice because we assumed wrong."),
            ("Sarah Chen", 92.0, 108.0, "Totally. I'll get that scheduled this week. Now, switching gears — you mentioned last time that you're interested in growing into a tech lead role. I've been thinking about that."),
            ("Marcus Johnson", 108.0, 125.0, "Yeah, I've been really keen on that. I feel like I've grown a lot technically over the past year and I want to start taking on more leadership responsibilities."),
            ("Sarah Chen", 125.0, 148.0, "I agree, you've earned it. Here's what I'd suggest as next steps. First, I'd like you to lead the Sprint 25 retrospective. It's a low-stakes way to practice facilitating team discussions and driving to action items."),
            ("Marcus Johnson", 148.0, 160.0, "I'd love that. I have some ideas about making our retros more structured — maybe using a start, stop, continue format."),
            ("Sarah Chen", 160.0, 180.0, "Perfect, bring those ideas. Second, I think mentoring would be a great growth area. Alex joined the team two months ago and could really benefit from someone guiding him on our frontend patterns and code review practices."),
            ("Marcus Johnson", 180.0, 195.0, "That makes sense. Alex is sharp but I've noticed he sometimes struggles with our component architecture. I could do weekly code pairing sessions with him."),
            ("Sarah Chen", 195.0, 210.0, "That's exactly the kind of initiative I want to see. Start with that and we'll revisit the tech lead conversation in our next quarterly review. Sound good?"),
            ("Marcus Johnson", 210.0, 222.0, "Sounds great. Thanks for the support, Sarah. I really appreciate you investing in my growth like this."),
            ("Sarah Chen", 222.0, 238.0, "Of course. You're one of our strongest engineers and I want to make sure you have a clear growth path. Alright, anything else on your mind before we wrap up?"),
            ("Marcus Johnson", 238.0, 250.0, "Nope, I think we covered everything. I'll get back to the dashboard and wait for that product sync before tackling the date picker."),
            ("Sarah Chen", 250.0, 262.0, "Perfect. Have a great rest of the week, Marcus."),
        ],
    },
    # Meeting 5: Product Roadmap
    {
        "title": "Q3 Product Roadmap Review",
        "date": datetime.now() - timedelta(days=4),
        "duration_seconds": 3600,  # 60 min
        "audio_url": AUDIO_FILES[2],
        "participants": ["Sarah Chen", "Elena Rodriguez", "Tom Baker", "Lisa Zhang"],
        "summary": "The leadership team reviewed the Q3 product roadmap, covering four major initiatives: the analytics platform launch, the mobile app redesign, the enterprise tier features, and the API v2 release. Tom presented market research showing strong demand for advanced analytics among enterprise customers, which validated the analytics platform as the top priority. Elena shared user research insights that informed the mobile redesign approach. The team debated whether to delay the API v2 release to Q4 to free up engineering capacity, ultimately deciding to ship a reduced scope API v2 with three endpoints instead of eight. Lisa raised concerns about technical debt accumulation and the team agreed to allocate 20 percent of engineering time to debt reduction.",
        "key_topics": [
            {"title": "Analytics platform — market demand", "timestamp_ref": 45.0},
            {"title": "Mobile redesign user research", "timestamp_ref": 300.0},
            {"title": "Enterprise tier feature scoping", "timestamp_ref": 600.0},
            {"title": "API v2 scope reduction", "timestamp_ref": 900.0},
            {"title": "Technical debt allocation", "timestamp_ref": 1200.0},
        ],
        "action_items": [
            {"text": "Finalize analytics platform PRD with market data", "assignee": "Tom Baker", "is_complete": True},
            {"text": "Share mobile redesign user research findings with eng", "assignee": "Elena Rodriguez", "is_complete": True},
            {"text": "Define reduced API v2 scope (3 priority endpoints)", "assignee": "Lisa Zhang", "is_complete": False},
            {"text": "Create technical debt backlog and prioritization framework", "assignee": "Lisa Zhang", "is_complete": False},
            {"text": "Present updated roadmap to board by end of month", "assignee": "Tom Baker", "is_complete": False},
        ],
        "transcript": [
            ("Tom Baker", 0.0, 15.0, "Welcome everyone. Today we're reviewing the Q3 roadmap and making some important prioritization decisions. I want to make sure we walk out of here with clear commitments."),
            ("Tom Baker", 15.0, 35.0, "Let me start with the market context. I've been analyzing our enterprise pipeline and the data is clear — advanced analytics is the number one requested feature. Forty-three percent of our enterprise prospects mention it as a deciding factor."),
            ("Sarah Chen", 35.0, 50.0, "That aligns with what we're hearing from our existing customers too. Three of our top ten accounts have explicitly asked for better reporting capabilities in their QBRs."),
            ("Tom Baker", 50.0, 68.0, "Exactly. So the analytics platform remains our top priority for Q3. The engineering team has already started on it, right Sarah?"),
            ("Sarah Chen", 68.0, 85.0, "Yes, we kicked off the first sprint this week. The core visualization engine is in progress and we're targeting a beta release by the end of August."),
            ("Elena Rodriguez", 85.0, 105.0, "On the mobile redesign front, I completed the user research last week. We interviewed fifteen users and ran usability tests on three prototype variants. The findings were really interesting."),
            ("Elena Rodriguez", 105.0, 128.0, "The key insight is that our users primarily use the mobile app for quick check-ins — viewing summaries and action items rather than deep transcript reading. That validates our decision to optimize the mobile experience for scanning rather than detailed analysis."),
            ("Tom Baker", 128.0, 145.0, "That's valuable insight. How does it change the mobile roadmap compared to what we had planned?"),
            ("Elena Rodriguez", 145.0, 168.0, "It means we should prioritize the summary view and notification system on mobile, and deprioritize the full transcript viewer. We can ship a read-only transcript as a v2 mobile feature. This actually reduces the initial mobile scope by about thirty percent."),
            ("Lisa Zhang", 168.0, 188.0, "That scope reduction on mobile is welcome news because I wanted to discuss something that's been worrying me — our technical debt. We've been accumulating it for three quarters now and it's starting to impact velocity."),
            ("Sarah Chen", 188.0, 205.0, "I agree. We've seen it in our sprint reviews — more time spent on bug fixes and workarounds, fewer features delivered per sprint. What's your recommendation, Lisa?"),
            ("Lisa Zhang", 205.0, 228.0, "I'd like to propose allocating twenty percent of engineering time to technical debt reduction. That's roughly one engineer per sprint dedicated to improving our codebase, updating dependencies, and addressing architectural issues."),
            ("Tom Baker", 228.0, 245.0, "Twenty percent is significant. Can we quantify the expected return? What velocity improvement would we see?"),
            ("Lisa Zhang", 245.0, 268.0, "Based on industry benchmarks and our own data, teams that invest in regular debt reduction typically see a fifteen to twenty-five percent velocity increase within two quarters. Right now, I estimate we're losing about ten percent of our capacity to workarounds."),
            ("Tom Baker", 268.0, 285.0, "That's a compelling argument. Sarah, can your team absorb this without delaying the analytics launch?"),
            ("Sarah Chen", 285.0, 305.0, "If we reduce the API v2 scope, yes. We were planning eight new endpoints but realistically, the top three cover eighty percent of the use cases. We could ship a focused API v2 with three endpoints and defer the rest to Q4."),
            ("Tom Baker", 305.0, 322.0, "I like that approach. Let's go with it. Lisa, can you define the three priority endpoints and get alignment from the partner integrations team?"),
            ("Lisa Zhang", 322.0, 338.0, "Absolutely. I already have a good sense of which ones are most requested. I'll have the scoping doc ready by next Friday."),
            ("Elena Rodriguez", 338.0, 355.0, "One more thing — with the mobile scope reduction, I can reallocate my design bandwidth to support the analytics platform. I know the dashboard needs some design attention for the enterprise tier."),
            ("Tom Baker", 355.0, 375.0, "Great, that's exactly the kind of cross-team flexibility we need. Let me summarize our Q3 priorities. One: analytics platform, full speed ahead. Two: mobile redesign, reduced scope focusing on summary view. Three: API v2, three priority endpoints. Four: twenty percent time to tech debt."),
            ("Sarah Chen", 375.0, 390.0, "And we should track the tech debt investment as a formal initiative with measurable outcomes. Lisa, can you create the backlog and a prioritization framework?"),
            ("Lisa Zhang", 390.0, 405.0, "I'll have it by end of next week. I'll categorize everything by impact and effort."),
            ("Tom Baker", 405.0, 425.0, "Perfect. I'll present the updated roadmap to the board by end of month. Thanks everyone — this was a productive discussion."),
        ],
    },
    # Meeting 6: Engineering Retro
    {
        "title": "Sprint 23 Retrospective",
        "date": datetime.now() - timedelta(days=5),
        "duration_seconds": 1800,  # 30 min
        "audio_url": AUDIO_FILES[1],
        "participants": ["Priya Patel", "Marcus Johnson", "David Kim", "Sarah Chen"],
        "summary": "The team conducted the Sprint 23 retrospective using a 'went well, didn't go well, action items' format. Key wins included the successful launch of the user settings feature and improved code review turnaround time. Challenges discussed were flaky CI tests causing merge delays, unclear acceptance criteria on two stories, and a production incident caused by an unreviewed config change. The team agreed on three process improvements: implementing a CI test reliability dashboard, requiring acceptance criteria sign-off before sprint starts, and adding a mandatory review step for all infrastructure config changes.",
        "key_topics": [
            {"title": "Sprint wins — settings launch", "timestamp_ref": 25.0},
            {"title": "CI test reliability issues", "timestamp_ref": 180.0},
            {"title": "Acceptance criteria process gap", "timestamp_ref": 340.0},
            {"title": "Production incident post-mortem", "timestamp_ref": 480.0},
        ],
        "action_items": [
            {"text": "Set up CI test reliability dashboard in Grafana", "assignee": "David Kim", "is_complete": False},
            {"text": "Add acceptance criteria sign-off step to sprint planning template", "assignee": "Sarah Chen", "is_complete": True},
            {"text": "Implement mandatory review for all infra config changes", "assignee": "David Kim", "is_complete": False},
            {"text": "Fix the three flakiest CI test suites identified this sprint", "assignee": "Priya Patel", "is_complete": True},
        ],
        "transcript": [
            ("Sarah Chen", 0.0, 15.0, "Alright team, let's do our Sprint 23 retro. Same format as usual — what went well, what didn't go well, and action items. Who wants to start with the wins?"),
            ("Marcus Johnson", 15.0, 32.0, "I'll go first. The user settings feature launched on Thursday with zero bugs reported so far. That's a great outcome considering the complexity of the permission model we built."),
            ("Priya Patel", 32.0, 48.0, "Agreed, that was a solid win. I also want to highlight that our code review turnaround time dropped from an average of 18 hours to 6 hours this sprint. The PR size guidelines we introduced are really helping."),
            ("David Kim", 48.0, 65.0, "Nice. I noticed that too — smaller PRs are so much easier to review. On the wins side, I also want to mention that we successfully migrated the user service to the new database cluster with zero downtime."),
            ("Sarah Chen", 65.0, 80.0, "All great wins. Now let's talk about what didn't go so well. I know CI reliability has been a pain point."),
            ("Priya Patel", 80.0, 102.0, "Yes, that's my biggest frustration this sprint. We had three separate occasions where the CI pipeline failed on flaky tests, blocking merges for hours. I ended up re-running the pipeline eight times across the sprint."),
            ("Marcus Johnson", 102.0, 118.0, "Same here. The integration tests for the notifications module are particularly bad. They fail about twenty percent of the time due to timing issues."),
            ("David Kim", 118.0, 138.0, "I've been tracking this and the flaky tests cost us roughly six engineering hours this sprint in wasted time. That's almost a full day of productivity lost."),
            ("Sarah Chen", 138.0, 155.0, "That's unacceptable. David, can you set up a dashboard that tracks CI test reliability over time? We need visibility into which test suites are the worst offenders."),
            ("David Kim", 155.0, 168.0, "Sure, I can set up a Grafana dashboard that pulls from our CI pipeline logs. I'll have it ready by mid-next-week."),
            ("Priya Patel", 168.0, 185.0, "And I'll commit to fixing the three flakiest test suites. I've already identified which ones they are — the notification integration tests, the webhook delivery tests, and the session timeout tests."),
            ("Sarah Chen", 185.0, 200.0, "Great. Next issue — acceptance criteria. Marcus, you mentioned in standup that two stories had unclear requirements."),
            ("Marcus Johnson", 200.0, 222.0, "Yeah, the export feature story and the bulk operations story both had vague acceptance criteria. I had to go back to product twice for clarification, which cost us about a day of back-and-forth each time."),
            ("Sarah Chen", 222.0, 240.0, "This is a recurring theme. I'm going to add a mandatory acceptance criteria sign-off step to our sprint planning template. No story enters the sprint without explicit, testable acceptance criteria approved by both product and engineering."),
            ("David Kim", 240.0, 262.0, "Love that. Now, the other thing we need to discuss is the production incident on Tuesday. A config change to our rate limiter went out without review and temporarily blocked legitimate API traffic for about thirty minutes."),
            ("Marcus Johnson", 262.0, 278.0, "That was my change, and I take responsibility. I treated it as a minor config tweak and pushed it directly without a PR review. In hindsight, any production config change should go through the same review process as code changes."),
            ("Sarah Chen", 278.0, 298.0, "I appreciate you owning that, Marcus. The lesson here isn't about blame — it's about process. David, can we implement a mandatory review step for all infrastructure and config changes, same as code reviews?"),
            ("David Kim", 298.0, 315.0, "Absolutely. I'll set up branch protection rules for our config repositories so that nothing can be merged without at least one approval."),
            ("Sarah Chen", 315.0, 340.0, "Perfect. Let me summarize our action items. David sets up the CI reliability dashboard and config review gates. Priya fixes the three flakiest test suites. I update the sprint planning template with acceptance criteria sign-off. Everyone clear?"),
            ("Priya Patel", 340.0, 348.0, "Crystal clear. Good retro everyone."),
            ("Marcus Johnson", 348.0, 356.0, "Agreed. Productive session."),
            ("David Kim", 356.0, 365.0, "Let's crush Sprint 24. See you all at standup tomorrow."),
        ],
    },
    # Meeting 7: Sales Pipeline
    {
        "title": "Sales Pipeline Review — June Forecast",
        "date": datetime.now() - timedelta(days=6),
        "duration_seconds": 2400,  # 40 min
        "audio_url": AUDIO_FILES[2],
        "participants": ["Tom Baker", "Aisha Thompson", "Ryan Cooper"],
        "summary": "The sales team reviewed the June pipeline forecast showing $1.2M in qualified opportunities across twelve deals. Tom reported that two enterprise deals totaling $400K are in final contract negotiations. Aisha presented three new inbound leads from the recent webinar campaign, one of which is a Fortune 500 company. Ryan provided an update on the partner channel, noting that two reseller partners have qualified leads worth $180K combined. The team identified a risk of deal slippage for the Meridian Corp deal due to a budget freeze and discussed mitigation strategies including offering a phased payment plan.",
        "key_topics": [
            {"title": "Pipeline overview — $1.2M forecast", "timestamp_ref": 20.0},
            {"title": "Enterprise deal negotiations", "timestamp_ref": 150.0},
            {"title": "Webinar campaign leads", "timestamp_ref": 380.0},
            {"title": "Partner channel update", "timestamp_ref": 550.0},
            {"title": "Meridian Corp deal risk mitigation", "timestamp_ref": 700.0},
        ],
        "action_items": [
            {"text": "Send revised contract to Pinnacle Systems by Wednesday", "assignee": "Tom Baker", "is_complete": True},
            {"text": "Schedule demo for Fortune 500 webinar lead (Globex Inc)", "assignee": "Aisha Thompson", "is_complete": False},
            {"text": "Follow up with reseller partners on qualified leads", "assignee": "Ryan Cooper", "is_complete": False},
            {"text": "Prepare phased payment proposal for Meridian Corp", "assignee": "Tom Baker", "is_complete": False},
            {"text": "Update CRM with latest pipeline stages and notes", "assignee": "Aisha Thompson", "is_complete": True},
        ],
        "transcript": [
            ("Tom Baker", 0.0, 16.0, "Let's do our weekly pipeline review. I've pulled up the June forecast. We're currently tracking 1.2 million in qualified opportunities across twelve active deals."),
            ("Tom Baker", 16.0, 35.0, "The big news is that we have two enterprise deals in final contract negotiations. Pinnacle Systems at 250K and DataFlow Inc at 150K. Both are expected to close by end of month."),
            ("Aisha Thompson", 35.0, 52.0, "That's encouraging. What's the confidence level on those two closing on time?"),
            ("Tom Baker", 52.0, 72.0, "Pinnacle is at ninety percent — we're just working through some procurement process formalities. DataFlow is around seventy-five percent. Their CTO is on board but they need final CFO sign-off."),
            ("Ryan Cooper", 72.0, 88.0, "For DataFlow, would it help if we provided an ROI analysis? I've seen that move the needle with finance teams in the past."),
            ("Tom Baker", 88.0, 105.0, "Great idea, Ryan. Actually, let me send them our customer success story from a similar-sized company. That combined with an ROI projection could tip the scales."),
            ("Aisha Thompson", 105.0, 125.0, "Moving on to new leads — the webinar we ran last week was a hit. We got forty-two registrations and thirty-one attendees. Of those, I've identified three high-quality leads."),
            ("Aisha Thompson", 125.0, 148.0, "The most exciting one is from Globex Incorporated — they're a Fortune 500 company. Their VP of Operations attended and asked several pointed questions about our enterprise features and security certifications."),
            ("Tom Baker", 148.0, 165.0, "A Fortune 500 lead from a webinar? That's exactly what we've been hoping for. Aisha, what's the next step with them?"),
            ("Aisha Thompson", 165.0, 182.0, "I've already sent a follow-up email with additional resources. I'm aiming to schedule a personalized demo next week. I want to make sure we bring our A-game for this one."),
            ("Ryan Cooper", 182.0, 200.0, "On the partner channel front, I have good news too. TechBridge Solutions and CloudFirst Partners both have qualified leads they've been nurturing. Combined pipeline from them is about 180K."),
            ("Tom Baker", 200.0, 218.0, "Nice. How mature are those leads? Are they demo-ready or still in discovery?"),
            ("Ryan Cooper", 218.0, 238.0, "TechBridge's lead is demo-ready — it's a mid-market logistics company looking for exactly our use case. CloudFirst's lead is earlier stage but the budget is already approved. I'm following up with both this week."),
            ("Aisha Thompson", 238.0, 258.0, "Now, I do want to flag a risk. The Meridian Corp deal — we had them at 85 percent likely to close, but I heard through our champion there that they've implemented a temporary budget freeze."),
            ("Tom Baker", 258.0, 278.0, "That's concerning. That's a 120K deal. Do we know how long the freeze is expected to last?"),
            ("Aisha Thompson", 278.0, 298.0, "Their champion says it's a quarter-end measure and should lift in July. But that means the deal likely slips from June to July or August."),
            ("Tom Baker", 298.0, 320.0, "Let's be proactive about this. I'll put together a phased payment plan proposal — maybe we can structure it so the first payment doesn't hit until Q3. That might give them a way to move forward despite the freeze."),
            ("Ryan Cooper", 320.0, 338.0, "Smart approach. We've done deferred payment structures before and they've worked well. Want me to pull the template from the Atlas deal we did last year?"),
            ("Tom Baker", 338.0, 355.0, "That would be perfect, thanks. Alright, let me tally our realistic forecast. If we close Pinnacle and DataFlow, that's 400K. Partner leads add another 180K potential. Minus the Meridian slip, we're looking at about 950K to 1.1M for June."),
            ("Aisha Thompson", 355.0, 372.0, "And if the Globex demo goes well, that could be a significant Q3 pipeline addition. I'll make sure to update the CRM with all the latest stages and notes today."),
            ("Tom Baker", 372.0, 390.0, "Excellent. Good work everyone. Let's keep the momentum going and close strong this month."),
        ],
    },
    # Meeting 8: Marketing Sync
    {
        "title": "Marketing Sync — Content Strategy Review",
        "date": datetime.now() - timedelta(days=7),
        "duration_seconds": 1500,  # 25 min
        "audio_url": AUDIO_FILES[0],
        "participants": ["Elena Rodriguez", "Aisha Thompson", "James Wright", "Lisa Zhang"],
        "summary": "The marketing team reviewed the content strategy for the upcoming quarter. Elena presented the blog editorial calendar covering twelve planned posts focusing on productivity, AI meeting tools, and remote work best practices. Aisha shared social media performance metrics showing a 34% increase in engagement on LinkedIn compared to last quarter. James proposed launching a podcast series interviewing customers about their meeting culture, which the team agreed to pilot with three episodes. Lisa suggested creating comparison landing pages for SEO targeting competitors' branded keywords. The team allocated budget for a freelance content writer to maintain the increased publishing cadence.",
        "key_topics": [
            {"title": "Blog editorial calendar", "timestamp_ref": 15.0},
            {"title": "Social media metrics review", "timestamp_ref": 180.0},
            {"title": "Podcast series proposal", "timestamp_ref": 330.0},
            {"title": "SEO competitive strategy", "timestamp_ref": 450.0},
        ],
        "action_items": [
            {"text": "Publish blog editorial calendar to shared drive", "assignee": "Elena Rodriguez", "is_complete": True},
            {"text": "Draft podcast pilot plan and budget estimate", "assignee": "James Wright", "is_complete": False},
            {"text": "Create SEO competitor comparison page outlines", "assignee": "Lisa Zhang", "is_complete": False},
            {"text": "Post freelance content writer job listing", "assignee": "Aisha Thompson", "is_complete": True},
            {"text": "Set up LinkedIn newsletter for weekly content distribution", "assignee": "Aisha Thompson", "is_complete": False},
        ],
        "transcript": [
            ("Elena Rodriguez", 0.0, 14.0, "Let's review our content strategy for Q3. I've been working on the blog editorial calendar and I have twelve posts planned across three main themes."),
            ("Elena Rodriguez", 14.0, 32.0, "Theme one is productivity — covering meeting best practices, time management, and async collaboration. Theme two is AI meeting tools — our bread and butter. Theme three is remote work best practices, which continues to drive strong organic traffic."),
            ("Aisha Thompson", 32.0, 48.0, "Before we dive into the blog plan, let me share some numbers that should inform our strategy. Our LinkedIn engagement is up thirty-four percent quarter over quarter. It's by far our best performing social channel."),
            ("James Wright", 48.0, 62.0, "That's a great stat. What type of content is performing best on LinkedIn? Is it the blog shares or the native posts?"),
            ("Aisha Thompson", 62.0, 82.0, "Native posts with personal insights from our team members are crushing it. The ones where Sarah shared her take on async meetings got three times the engagement of a standard blog share. People want authentic perspectives, not just links."),
            ("Lisa Zhang", 82.0, 98.0, "That aligns with what I'm seeing in our SEO data too. Our thought leadership content ranks much better than our feature-focused articles. Google is rewarding depth and expertise."),
            ("Elena Rodriguez", 98.0, 118.0, "Good to know. I'll adjust the editorial calendar to include more opinion and thought leadership pieces rather than pure how-to content. Should we increase our publishing frequency?"),
            ("Aisha Thompson", 118.0, 135.0, "I think we should go from two posts per week to three. But that means we need more bandwidth. I'd suggest hiring a freelance content writer to handle the how-to and best practices articles while our team focuses on thought leadership."),
            ("James Wright", 135.0, 158.0, "Speaking of content formats, I've been thinking we should launch a podcast. Customer interviews about meeting culture, productivity tips from leaders, maybe some behind-the-scenes looks at how teams use our product."),
            ("Elena Rodriguez", 158.0, 175.0, "I love that idea. Podcasts are great for building brand affinity and they can be repurposed into blog posts, social clips, and newsletter content. What would the format look like?"),
            ("James Wright", 175.0, 195.0, "I'm thinking twenty to thirty minute episodes, released biweekly. Each episode features one customer or thought leader. I can host the first season and we can evaluate after three pilot episodes."),
            ("Lisa Zhang", 195.0, 212.0, "Count me in for the podcast. I can handle the technical setup — recording, editing, distribution. I've actually done some podcast production before."),
            ("Aisha Thompson", 212.0, 228.0, "Let's do it. James, can you draft a pilot plan with budget estimates? We'll need a decent microphone setup and maybe some intro music produced."),
            ("James Wright", 228.0, 242.0, "I'll have it ready by next week. I already have two customers in mind who'd make great first guests."),
            ("Lisa Zhang", 242.0, 262.0, "One more thing I want to propose — SEO comparison pages. Competitors like Otter and Grain are bidding on each other's branded keywords. We should create landing pages that compare our product to theirs, targeting those same keywords."),
            ("Elena Rodriguez", 262.0, 280.0, "That's a solid SEO play. We just need to be careful about tone — factual comparisons, not attack ads. Can you outline three or four competitor comparison pages?"),
            ("Lisa Zhang", 280.0, 295.0, "Absolutely. I'll focus on our top four competitors and create outlines that highlight where we genuinely differentiate. I'll have the outlines ready for review by Friday."),
            ("Aisha Thompson", 295.0, 310.0, "Perfect. To summarize — we're increasing blog cadence to three per week with a freelance hire, piloting a podcast with three episodes, and creating SEO comparison pages. Anything else?"),
            ("Elena Rodriguez", 310.0, 325.0, "Just one thing — Aisha, can you set up a LinkedIn newsletter? It would give us a direct distribution channel for our weekly content. LinkedIn newsletters have great open rates."),
            ("Aisha Thompson", 325.0, 340.0, "Great call. I'll set that up this week. Alright team, we've got a full plate. Let's execute!"),
        ],
    },
]


def seed_database(db: Session) -> None:
    """Seed the database with realistic meeting data. Only runs if the meetings table is empty."""
    existing = db.query(Meeting).first()
    if existing:
        return  # Database already seeded

    print("🌱 Seeding database with sample data...")

    # Create participants
    participants_map: dict[str, Participant] = {}
    for p_data in PARTICIPANTS_DATA:
        participant = Participant(name=p_data["name"], email=p_data["email"])
        db.add(participant)
        participants_map[p_data["name"]] = participant
    db.flush()

    # Create meetings with all related data
    for meeting_data in MEETINGS_DATA:
        meeting = Meeting(
            title=meeting_data["title"],
            date=meeting_data["date"],
            duration_seconds=meeting_data["duration_seconds"],
            audio_url=meeting_data["audio_url"],
        )
        db.add(meeting)
        db.flush()

        # Link participants
        for p_name in meeting_data["participants"]:
            if p_name in participants_map:
                meeting.participants.append(participants_map[p_name])

        # Add transcript lines
        for i, (speaker, start, end, text) in enumerate(meeting_data["transcript"]):
            line = TranscriptLine(
                meeting_id=meeting.id,
                speaker=speaker,
                start_time=start,
                end_time=end,
                text=text,
                order_index=i,
            )
            db.add(line)

        # Add summary
        summary = Summary(
            meeting_id=meeting.id,
            summary_text=meeting_data["summary"],
        )
        db.add(summary)

        # Add key topics
        for topic_data in meeting_data["key_topics"]:
            topic = KeyTopic(
                meeting_id=meeting.id,
                title=topic_data["title"],
                timestamp_ref=topic_data.get("timestamp_ref"),
            )
            db.add(topic)

        # Add action items
        for ai_data in meeting_data["action_items"]:
            action_item = ActionItem(
                meeting_id=meeting.id,
                text=ai_data["text"],
                assignee=ai_data.get("assignee"),
                is_complete=ai_data.get("is_complete", False),
            )
            db.add(action_item)

    db.commit()
    print(f"✅ Seeded {len(MEETINGS_DATA)} meetings with transcripts, summaries, and action items.")
