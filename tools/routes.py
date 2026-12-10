import re
from enum import Enum


class AppRoute(str, Enum):
    LOGIN = "./#/auth/login"
    REGISTRATION = "./#/auth/registration"
    DASHBOARD = "./#/dashboard"
    COURSES = "./#/courses"
    COURSES_CREATE = "./#/courses/create"

    def url_pattern(self, nested: bool = False) -> re.Pattern[str]:
        route = re.escape(self.value.lstrip("."))
        suffix = r"/.+" if nested else ""
        return re.compile(rf".*{route}{suffix}$")
