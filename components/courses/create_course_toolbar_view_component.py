import allure

from playwright.sync_api import Page

from components.base_component import BaseComponent
from elements.button import Button
from elements.text import Text


class CreateCourseToolbarViewComponent(BaseComponent):
    def __init__(self, page: Page):
        super().__init__(page)

        self.title = Text(page, 'create-course-toolbar-title-text', 'Course toolbar title')
        self.submit_button = Button(
            page, 'create-course-toolbar-create-course-button', 'Submit course'
        )

    @allure.step("Check visible create course toolbar: title=\"{title}\"")
    def check_visible(self, title: str = 'Create course', is_submit_disabled: bool = True):
        self.title.check_visible()
        self.title.check_have_text(title)
        self.submit_button.check_visible()
        if is_submit_disabled:
            self.submit_button.check_disabled()
        else:
            self.submit_button.check_enabled()

    def click_create_course_button(self):
        self.submit_button.click()

    def click_save_course_button(self):
        self.submit_button.click()
