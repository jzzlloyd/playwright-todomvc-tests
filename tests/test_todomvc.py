"""TodoMVC 自动化测试示例 —— 蒋尊尊的第一个 Playwright 项目。

被测对象：本地 app/ 目录下的 TodoMVC（React 版），用 Python 内置
http.server 在本地起服务，不依赖外网，任何电脑上都能跑。
覆盖场景：添加待办、标记完成、筛选、删除、计数校验。
运行方式：pytest -v
"""
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

APP_DIR = Path(__file__).resolve().parent.parent / "app"


@pytest.fixture(scope="session")
def base_url():
    # 直接用 file:// 打开本地页面，不依赖任何服务器
    return (APP_DIR / "index.html").as_uri()


@pytest.fixture()
def todo_page(page: Page, base_url: str) -> Page:
    page.goto(base_url)
    page.evaluate("localStorage.clear()")
    page.reload()
    return page


def add_todo(page: Page, text: str) -> None:
    box = page.get_by_placeholder("What needs to be done?")
    box.fill(text)
    box.press("Enter")


def test_add_todo(todo_page: Page):
    add_todo(todo_page, "给紫絮做早饭")
    expect(todo_page.locator(".todo-list li label")).to_have_text("给紫絮做早饭")
    expect(todo_page.locator(".todo-count")).to_contain_text("1 item left")


def test_add_multiple_and_count(todo_page: Page):
    for item in ["产检预约", "还花呗", "走五千步"]:
        add_todo(todo_page, item)
    expect(todo_page.locator(".todo-list li")).to_have_count(3)
    expect(todo_page.locator(".todo-count")).to_contain_text("3 items left")


def test_complete_todo(todo_page: Page):
    add_todo(todo_page, "投简历")
    add_todo(todo_page, "学 Playwright")
    todo_page.locator(".todo-list li").first.locator(".toggle").check()
    expect(todo_page.locator(".todo-count")).to_contain_text("1 item left")


def test_filter_active_and_completed(todo_page: Page):
    add_todo(todo_page, "任务A")
    add_todo(todo_page, "任务B")
    todo_page.locator(".todo-list li").first.locator(".toggle").check()

    todo_page.get_by_role("link", name="Active").click()
    expect(todo_page.locator(".todo-list li label")).to_have_text(["任务B"])

    todo_page.get_by_role("link", name="Completed").click()
    expect(todo_page.locator(".todo-list li label")).to_have_text(["任务A"])


def test_delete_todo(todo_page: Page):
    add_todo(todo_page, "要删掉的任务")
    item = todo_page.locator(".todo-list li").first
    item.hover()
    item.locator(".destroy").click()
    expect(todo_page.locator(".todo-list li")).to_have_count(0)


def test_clear_completed(todo_page: Page):
    add_todo(todo_page, "已完成任务")
    add_todo(todo_page, "未完成任务")
    todo_page.locator(".todo-list li").first.locator(".toggle").check()
    todo_page.get_by_role("button", name="Clear completed").click()
    expect(todo_page.locator(".todo-list li label")).to_have_text(["未完成任务"])
