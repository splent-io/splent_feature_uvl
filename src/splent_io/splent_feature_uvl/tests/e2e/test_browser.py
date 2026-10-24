"""
End-to-end tests for splent_feature_uvl: what a UVL model adds to the file
workbench, in a browser.

Run with:  splent feature:test splent_feature_uvl --e2e
(needs the seeded sample datasets and models: splent db:seed)
"""

import time

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from splent_framework.environment.host import get_host_for_selenium_testing
from splent_framework.selenium.common import close_driver, initialize_driver


@pytest.fixture()
def browser():
    driver = initialize_driver()
    yield driver
    close_driver(driver)


def _editor_text(driver):
    return driver.execute_script(
        "const c = document.querySelector('.CodeMirror');"
        "return c && c.CodeMirror ? c.CodeMirror.getValue() : '';"
    )


def _click(browser, element):
    browser.execute_script(
        "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", element
    )
    time.sleep(0.3)
    element.click()


def test_a_model_opens_in_the_uvl_mode(browser):
    host = get_host_for_selenium_testing()
    browser.get(f"{host}/doi/10.1234/dataset1/")
    wait = WebDriverWait(browser, 20)

    wait.until(lambda d: _editor_text(d).startswith("features"))

    assert browser.find_elements(By.CSS_SELECTOR, ".CodeMirror .cm-uvl-keyword")


def test_the_latex_export_shows_the_code(browser):
    host = get_host_for_selenium_testing()
    browser.get(f"{host}/doi/10.1234/dataset1/")
    wait = WebDriverWait(browser, 20)
    wait.until(lambda d: _editor_text(d))

    _click(browser, browser.find_element(By.ID, "workbench-export-latex"))
    wait.until(EC.visibility_of_element_located((By.ID, "latexExportModal")))
    browser.find_element(By.ID, "latexExportViewOption").click()
    wait.until(EC.visibility_of_element_located((By.ID, "latexViewModal")))

    assert (
        "\\usepackage{uvlhighlight}"
        in browser.find_element(By.ID, "latexCodeBlock").text
    )
