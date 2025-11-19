import pytest
from playwright.sync_api import Page, expect

def test_history_page_from_menu(page: Page):
    # 1. Otevření hlavní stránky
    page.goto("https://www.hc-vitkovice.cz/")

    # 2. Kliknutí na záložku "Klub" 
    klub_tab = page.locator("a.menu-link", has_text="Klub")
    klub_tab.click()

    # 3. Kliknutí na podzáložku "Historie klubu"
    history_link = page.locator("a[href='/historie-klubu']")
    history_link.click()

    # 4. Ověření, že se otevřela správná stránka
    expect(page).to_have_url("https://www.hc-vitkovice.cz/historie-klubu")

def test_accept_only_necessary_cookies(page: Page):
    # 1. Otevření hlavní stránky
    page.goto("https://www.hc-vitkovice.cz/")

    # 2. Nalezení tlačítka
    only_necessary_button = page.locator("#c-s-bn")

    # 3. Kliknutí na tlačítko
    only_necessary_button.click()

    # 4. Ověření, že cookie banner už není viditelný
    cookie_banner = page.locator("#cm")
    expect(cookie_banner).to_be_hidden()

def test_facebook_link_footer(page: Page, context):
    # 1. Otevření hlavní stránky
    page.goto("https://www.hc-vitkovice.cz/")

    # 2. Nalezení odkazu na Facebook v konkrétní části (footer)
    facebook_link = page.locator("footer a[title='Přejít na náš Facebook']")

    # 3. Očekávání, že kliknutí otevře nové okno
    with context.expect_page() as new_page_info:
        facebook_link.click()

    # 4. Získání nově otevřené stránky
    new_page = new_page_info.value

    # 5. Ověření, že URL je správná
    expect(new_page).to_have_url("https://www.facebook.com/hcvitkovice")


