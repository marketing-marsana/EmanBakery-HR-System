#!/usr/bin/env python3
import argparse
import asyncio
from pathlib import Path

from playwright.async_api import async_playwright

SECTIONS = [
    (1, "People Management (Core HR)", "SECTION1_PEOPLE_MANAGEMENT_SCREENSHOTS.md", "https://app.arcade.software/share/vDTdrXKCKr0IdwSOByw3?ref=share-link", "HR_Step", 14),
    (2, "Payroll", "SECTION2_PAYROLL_SCREENSHOTS.md", "https://app.arcade.software/share/TlzNR05oZuqwwJa2iCNn?ref=share-link", "Payroll_Step", 14),
    (3, "Time & Attendance (T&A)", "SECTION3_TIME_ATTENDANCE_SCREENSHOTS.md", "https://demo.arcade.software/l8FeDSbQEW8X16oyL9fV", "TnA_Step", 12),
    (4, "Compliance (Government Integrations)", "SECTION4_COMPLIANCE_SCREENSHOTS.md", "https://app.arcade.software/share/mkufMHhp8Y2IhaDurYsz?ref=share-link", "Compliance_Step", 16),
    (5, "ATS (Applicant Tracking System)", "SECTION5_ATS_SCREENSHOTS.md", "https://app.arcade.software/share/5ov7aldIcylI5SgMN8vs?ref=share-link", "ATS_Step", 14),
    (6, "Engagement", "SECTION6_ENGAGEMENT_SCREENSHOTS.md", "https://app.arcade.software/share/nFfpt4d08ZLGi3HjZlIQ?ref=share-link", "Engagement_Step", 14),
    (7, "Performance Management", "SECTION7_PERFORMANCE_SCREENSHOTS.md", "https://app.arcade.software/share/7XUQ2BnUBPbwcwm7ld73?ref=share-link", "Performance_Step", 16),
    (8, "Salary Benchmarking", "SECTION8_SALARY_BENCHMARKING_SCREENSHOTS.md", "https://app.arcade.software/share/xUHuRtE0oDZwh559gVzl?ref=share-link", "SalaryBench_Step", 16),
    (9, "Travel Management", "SECTION9_TRAVEL_MANAGEMENT_SCREENSHOTS.md", "https://app.arcade.software/share/xtYjhxmtzaQx0nksN2VO?ref=share-link", "Travel_Step", 16),
    (10, "Expense Management", "SECTION10_EXPENSE_MANAGEMENT_SCREENSHOTS.md", "https://app.arcade.software/share/96LaZSAjJQd0xJbQnYIK?ref=share-link", "Expense_Step", 16),
]


async def click_start(page):
    for name in ("Play", "Get Started"):
        btn = page.get_by_role("button", name=name)
        if await btn.count() > 0:
            await btn.first.click()
            return


def write_index(repo_root: Path, md_file: str, title: str, url: str, prefix: str, steps: int):
    out = repo_root / md_file
    lines = [
        f"# Section {md_file.split('_',1)[0].replace('SECTION','')}: {title} — Screenshot Files",
        "",
        "Captured from:",
        f"- {url}",
        "",
        "## Screenshot files",
    ]
    for i in range(1, steps + 1):
        name = f"{prefix}_{i:02d}.png"
        lines.append(f"{i}. {name} — screenshots/{name}")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


async def capture(repo_root: Path, section_number: int | None):
    screenshots_dir = repo_root / "screenshots"
    screenshots_dir.mkdir(exist_ok=True)

    async with async_playwright() as p:
        browser = await p.firefox.launch(headless=True)
        context = await browser.new_context(viewport={"width": 1920, "height": 1080})
        page = await context.new_page()

        for n, title, md, url, prefix, steps in SECTIONS:
            if section_number is not None and n != section_number:
                continue
            print(f"Capturing section {n}: {title}")
            await page.goto(url, wait_until="domcontentloaded", timeout=120000)
            await page.wait_for_timeout(2500)
            await click_start(page)
            await page.wait_for_timeout(1200)

            for i in range(1, steps + 1):
                name = f"{prefix}_{i:02d}.png"
                await page.screenshot(path=str(screenshots_dir / name), full_page=False)
                print(f"  {name}")
                await page.keyboard.press("ArrowRight")
                await page.wait_for_timeout(500)

            write_index(repo_root, md, title, url, prefix, steps)

        await browser.close()


def main():
    parser = argparse.ArgumentParser(description="Capture all Arcade section screenshots into screenshots/ and update SECTION*.md indexes.")
    parser.add_argument("--section", type=int, default=None, help="Capture only one section number (1-10)")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    asyncio.run(capture(repo_root, args.section))


if __name__ == "__main__":
    main()
