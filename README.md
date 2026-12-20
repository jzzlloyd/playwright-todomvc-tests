# Playwright 自动化测试练习项目

用 Python + Playwright + pytest 对 TodoMVC 演示站做 UI 自动化测试。

## 覆盖场景
- 添加单条/多条待办并校验计数
- 标记完成
- Active / Completed 筛选
- 删除待办
- 清除已完成

## 运行
```bash
python3 -m venv .venv
.venv/bin/pip install playwright pytest pytest-playwright
.venv/bin/playwright install chromium
.venv/bin/pytest -v
```

## 学到的点
- 定位器优先级：get_by_placeholder / get_by_role / get_by_test_id，少用脆弱的 CSS 路径
- expect 断言自带等待，不用 time.sleep
- fixture 统一打开页面，测试之间互不干扰
