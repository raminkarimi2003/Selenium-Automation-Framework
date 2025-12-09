import os
import pytest
from selenium import webdriver


@pytest.fixture()
def driver_with_url(request):
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(5)

    def _start(url):
        driver.get(url)
        return driver

    request.node.driver = driver
    yield _start
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when in ("call", "setup"):
        xfail = hasattr(report, "wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            driver = getattr(item, "driver", None)
            if driver:
                # Save screenshot
                reports_dir = os.path.join(os.getcwd(), "reports")
                os.makedirs(reports_dir, exist_ok=True)

                screenshot_name = report.nodeid.replace("::", "_").replace("/", "_") + ".png"
                file_path = os.path.join(reports_dir, screenshot_name)
                driver.save_screenshot(file_path)
                print(f"📸 Saved screenshot: {file_path}")

                # Embed in HTML report if --html option is used
                html_report_path = getattr(item.config.option, "htmlpath", None)
                if html_report_path:
                    relative_path = os.path.relpath(file_path, start=os.path.dirname(html_report_path))
                    pytest_html = item.config.pluginmanager.getplugin("html")
                    if pytest_html:
                        extra.append(pytest_html.extras.html(
                            f'<div><img src="{relative_path}" alt="screenshot" '
                            f'style="width:600px;height:300px;" onclick="window.open(this.src)" align="right"/></div>'
                        ))

        report.extra = extra

