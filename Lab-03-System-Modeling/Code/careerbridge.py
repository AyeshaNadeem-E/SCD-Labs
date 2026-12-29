"""CareerBridge: Lab 3, Task 2 (object-oriented design)."""
import hashlib
import json
from abc import ABC, abstractmethod
from datetime import date, datetime
from pathlib import Path

APPLICATION_STATUSES = ("Submitted", "Under Review", "Shortlisted", "Rejected", "Selected")


class Skill:
    def __init__(self, name, category):
        self.name, self.category = name, category


class Course:
    def __init__(self, code, title, semester):
        self.code, self.title, self.semester = code, title, semester


class StudentProfile:
    def __init__(self, degree_program, semester, completed_courses, skills,
                 projects, interests, preferred_city, work_mode):
        self.degree_program, self.semester = degree_program, semester
        self.completed_courses, self.skills = completed_courses, skills
        self.projects, self.interests = projects, interests
        self.preferred_city, self.work_mode = preferred_city, work_mode

    def has_course(self, code):
        return code in self.completed_courses

    def has_skill(self, skill):
        return skill.lower() in (s.lower() for s in self.skills)

    def add_skill(self, skill):
        if self.has_skill(skill):
            return False
        self.skills.append(skill)
        return True

    def completion_percentage(self):
        values = list(vars(self).values())
        return round(100 * sum(bool(v) for v in values) / len(values))


class User(ABC):
    def __init__(self, user_id, name, email, password):
        self.user_id, self.name, self.email = user_id, name, email
        self.__password_hash = self.__hash(password)

    def __hash(self, password):
        # PBKDF2 with the user id as salt (enough for a lab demo)
        return hashlib.pbkdf2_hmac("sha256", password.encode(),
                                   self.user_id.encode(), 100_000)

    def verify_password(self, password):
        return self.__hash(password) == self.__password_hash

    def change_password(self, old_password, new_password):
        if not self.verify_password(old_password) or len(new_password) < 6:
            return False
        self.__password_hash = self.__hash(new_password)
        return True

    def can_message(self):
        return True

    @abstractmethod
    def dashboard_summary(self):
        """One-line dashboard text."""


class Student(User):
    def __init__(self, user_id, name, email, password, profile):
        super().__init__(user_id, name, email, password)
        self.profile = profile          # composition
        self.applications, self.saved_posts = [], []

    def save_post(self, post):
        if post in self.saved_posts:
            return False
        self.saved_posts.append(post)
        return True

    def dashboard_summary(self):
        return (f"Student {self.name}: profile {self.profile.completion_percentage()}% complete, "
                f"semester {self.profile.semester}, {len(self.applications)} application(s), "
                f"{len(self.saved_posts)} saved post(s)")


class CompanyUser(User):
    def __init__(self, user_id, name, email, password, company, job_title, role="company"):
        super().__init__(user_id, name, email, password)
        self.company, self.job_title, self.role = company, job_title, role

    def update_application_status(self, application, new_status):
        if application.opportunity.company is not self.company:
            return False
        return application.update_status(new_status)

    def dashboard_summary(self):
        return (f"{self.name} ({self.job_title}) at {self.company.name}: "
                f"{len(self.company.opportunities)} opportunity(ies)")


class Mentor(CompanyUser):
    def __init__(self, user_id, name, email, password, company, job_title,
                 expertise, approved=False):
        super().__init__(user_id, name, email, password, company, job_title, "mentor")
        self.expertise, self.approved = expertise, approved

    def can_message(self):
        return self.approved

    def dashboard_summary(self):
        state = "approved" if self.approved else "pending"
        return (f"Mentor {self.name} ({self.company.name}), {state} - "
                f"expertise: {', '.join(self.expertise)}")


class Administrator(User):
    def verify_company(self, company, approve):
        company.verified = approve
        return f"{company.name} {'verified' if approve else 'rejected'}"

    def approve_mentor(self, mentor):
        mentor.approved = True
        return True

    def dashboard_summary(self):
        return f"Administrator {self.name}: manages company verification and moderation"


class Company:
    def __init__(self, company_id, name, industry, city, verified=False):
        self.company_id, self.name, self.industry = company_id, name, industry
        self.city, self.verified = city, verified
        self.opportunities = []         # aggregation

    def publish_opportunity(self, opportunity):
        if not self.verified:
            raise PermissionError(f"{self.name} is not verified")
        self.opportunities.append(opportunity)
        return True

    def open_opportunities(self, today):
        return [o for o in self.opportunities if o.is_open(today)]


class Opportunity:
    def __init__(self, opp_id, title, company, opp_type, required_courses,
                 mandatory_skills, preferred_skills, min_semester, location,
                 work_mode, duration_months, stipend, positions, deadline):
        self.opp_id, self.title, self.company = opp_id, title, company
        self.opp_type, self.required_courses = opp_type, required_courses
        self.mandatory_skills, self.preferred_skills = mandatory_skills, preferred_skills
        self.min_semester, self.location, self.work_mode = min_semester, location, work_mode
        self.duration_months, self.stipend = duration_months, stipend
        self.positions, self.deadline = positions, deadline

    def is_open(self, today):
        return today <= self.deadline and self.positions > 0


class EligibilityResult:
    def __init__(self, status, matched, missing, match_score, reasons):
        self.status, self.matched, self.missing = status, matched, missing
        self.match_score, self.reasons = match_score, reasons

    def explain(self):
        return (f"Status: {self.status}\nMatched: {', '.join(self.matched) or '-'}\n"
                f"Missing: {', '.join(self.missing) or '-'}\nMatch score: {self.match_score}\n"
                f"{'; '.join(self.reasons)}")


class EligibilityEngine:
    def calculate_match_score(self, profile, opportunity):
        preferred = opportunity.preferred_skills
        if not preferred:
            return None
        return 100 * sum(profile.has_skill(s) for s in preferred) / len(preferred)

    def evaluate(self, profile, opportunity):
        checks = [(f"Semester {opportunity.min_semester}+",
                   profile.semester >= opportunity.min_semester)]
        checks += [(f"Course {c}", profile.has_course(c)) for c in opportunity.required_courses]
        checks += [(f"Skill {s}", profile.has_skill(s)) for s in opportunity.mandatory_skills]
        matched = [label for label, ok in checks if ok]
        missing = [label for label, ok in checks if not ok]
        reasons = [f"Mandatory requirement not met: {m}" for m in missing]
        score = self.calculate_match_score(profile, opportunity)
        if missing:
            status = "Not Eligible"
        elif score is not None and score < 50:
            status = "Partially Eligible"
        else:
            status = "Eligible"
        for skill in opportunity.preferred_skills:
            label = f"Preferred skill {skill}"
            (matched if profile.has_skill(skill) else missing).append(label)
        return EligibilityResult(status, matched, missing, score, reasons)


class RecommendationEngine:
    def __init__(self, learning_resources):
        self.learning_resources = learning_resources

    def recommend(self, missing, interests):
        steps = []
        for label in missing:
            name = label.split("skill ")[-1].replace("Skill ", "")
            if label.startswith("Course "):
                steps.append(f"Complete {label}")
            elif name in self.learning_resources:
                steps.append(f"Learn {name}: {self.learning_resources[name]}")
        if interests:
            steps.append(f"Build a project in {interests[0]}")
        return steps


class Application:
    def __init__(self, app_id, student, opportunity, applied_on):
        self.app_id, self.student, self.opportunity = app_id, student, opportunity
        self.applied_on, self.status = applied_on, "Submitted"

    def update_status(self, new_status):
        if new_status not in APPLICATION_STATUSES:
            raise ValueError(f"Invalid status: {new_status}")
        self.status = new_status
        return True


class Comment:
    def __init__(self, author, text, created_on):
        self.author, self.text, self.created_on = author, text, created_on


class Post:
    def __init__(self, post_id, author, title, category, content, created_on):
        self.post_id, self.author, self.title = post_id, author, title
        self.category, self.content, self.created_on = category, content, created_on
        self.comments, self.reactions = [], {}

    def react(self, user_id, reaction="like"):
        self.reactions[user_id] = reaction
        return len(self.reactions)

    def add_comment(self, comment):
        self.comments.append(comment)
        return len(self.comments)


class Message:
    def __init__(self, sender, receiver, text, sent_at=None):
        self.sender, self.receiver, self.text = sender, receiver, text
        self.sent_at = sent_at or datetime.now()


class Conversation:
    def __init__(self, student, other):
        self.student, self.other = student, other
        self.messages = []              # composition

    def send(self, sender, text, sent_at=None):
        if sender not in (self.student, self.other):
            raise PermissionError("Only participants may write")
        receiver = self.other if sender is self.student else self.student
        if not self.other.can_message():
            raise PermissionError("Messaging is not allowed with this user")
        message = Message(sender, receiver, text, sent_at)
        self.messages.append(message)
        return message

    def history(self):
        return [f"[{m.sent_at:%Y-%m-%d %H:%M}] {m.sender.name}: {m.text}" for m in self.messages]


class Notification:
    def __init__(self, user_id, text, created_on):
        self.user_id, self.text, self.created_on = user_id, text, created_on
        self.read = False

    def mark_read(self):
        self.read = True


class CareerBridgePlatform:
    def __init__(self):
        self.courses, self.skills, self.companies, self.users = {}, {}, {}, {}
        self.opportunities, self.posts = {}, {}
        self.applications, self.notifications = [], []
        self.engine = EligibilityEngine()
        self.recommender = RecommendationEngine({})

    def load_dataset(self, path):
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        self.courses = {c["code"]: Course(**c) for c in data["courses"]}
        self.skills = {s["name"]: Skill(**s) for s in data["skills"]}
        self.recommender = RecommendationEngine(data["learning_resources"])
        self.companies = {c["company_id"]: Company(**c) for c in data["companies"]}
        for a in data["administrators"]:
            self.users[a["user_id"]] = Administrator(**a)
        for key, cls in (("company_users", CompanyUser), ("mentors", Mentor)):
            for row in data[key]:
                row["company"] = self.companies[row.pop("company_id")]
                self.users[row["user_id"]] = cls(**row)
        for row in data["students"]:
            row["profile"] = StudentProfile(**row["profile"])
            self.users[row["user_id"]] = Student(**row)
        for row in data["opportunities"]:
            row["company"] = self.companies[row.pop("company_id")]
            row["deadline"] = date.fromisoformat(row["deadline"])
            opp = Opportunity(**row)
            self.opportunities[opp.opp_id] = opp
            if opp.company.verified:    # unverified companies cannot publish
                opp.company.publish_opportunity(opp)
        for row in data["posts"]:
            row["author"] = self.users[row.pop("author_id")]
            row["created_on"] = date.fromisoformat(row["created_on"])
            self.posts[row["post_id"]] = Post(**row)

    def notify(self, user_id, text, today):
        note = Notification(user_id, text, today)
        self.notifications.append(note)
        return note

    def get_notifications(self, user_id):
        return [n for n in self.notifications if n.user_id == user_id]

    def search_opportunities(self, today, keyword="", location="", work_mode=""):
        return [o for c in self.companies.values() if c.verified
                for o in c.open_opportunities(today)
                if keyword.lower() in o.title.lower()
                and location.lower() in o.location.lower()
                and work_mode in ("", o.work_mode)]

    def evaluate(self, student_id, opp_id):
        return self.engine.evaluate(self.users[student_id].profile, self.opportunities[opp_id])

    def apply_for_opportunity(self, student_id, opp_id, today):
        student, opp = self.users[student_id], self.opportunities[opp_id]
        if not opp.company.verified or not opp.is_open(today):
            raise ValueError("Opportunity is not open")
        if any(a.opportunity is opp for a in student.applications):
            raise ValueError("Already applied")
        if self.evaluate(student_id, opp_id).status != "Eligible":
            raise ValueError("Student is not eligible")
        application = Application(f"APP{len(self.applications) + 1:03}", student, opp, today)
        self.applications.append(application)
        student.applications.append(application)
        self.notify(student_id, f"Application submitted: {opp.title}", today)
        return application


def main():
    today = date(2026, 12, 1)
    app = CareerBridgePlatform()
    app.load_dataset(Path(__file__).with_name("careerbridge_dataset.json"))

    print("Open opportunities:")
    for opp in app.search_opportunities(today):
        print(f"  {opp.opp_id} {opp.title} ({opp.company.name})")

    student = app.users["S001"]
    result = app.evaluate("S001", "O001")
    print("\n" + result.explain())
    print(app.recommender.recommend(result.missing, student.profile.interests))

    application = app.apply_for_opportunity("S001", "O001", today)
    app.users["CU001"].update_application_status(application, "Shortlisted")
    print(f"\n{application.app_id}: {application.status}")

    chat = Conversation(student, app.users["M001"])
    chat.send(student, "Which projects should I build?", datetime(2026, 12, 1, 10, 30))
    print("\n".join(chat.history()))

    print()
    for user in app.users.values():
        print(user.dashboard_summary())


if __name__ == "__main__":
    main()
