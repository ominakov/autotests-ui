from playwright.sync_api import expect

from elements.base_element import BaseElement


class Button(BaseElement):
    def check_enabled(self, **kwargs):
        expect(self.get_locator(**kwargs)).to_be_enabled()

    def check_disabled(self, **kwargs):
        expect(self.get_locator(**kwargs)).to_be_disabled()
