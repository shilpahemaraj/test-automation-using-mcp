from mcp.server.fastmcp import FastMCP
from playwright.async_api import async_playwright, Browser, Page, Playwright
from typing import Dict, Optional
import asyncio

# Create an MCP server
mcp = FastMCP("playwrightMCP")

# --------------------------------------------------
# Playwright Configuration
# --------------------------------------------------

class PlaywrightBrowser:
    """Singleton class to manage Playwright browser instance"""
    _instance = None
    _browser: Optional[Browser] = None
    _playwright: Optional[Playwright] = None
    
    @classmethod
    async def get_browser(cls) -> Browser:
        """Get or create browser instance"""
        if cls._browser is None:
            cls._playwright = await async_playwright().start()
            cls._browser = await cls._playwright.chromium.launch(headless=False)
        return cls._browser
    
    @classmethod
    async def close_browser(cls):
        """Close browser and playwright instance"""
        if cls._browser:
            await cls._browser.close()
            cls._browser = None
        if cls._playwright:
            await cls._playwright.stop()
            cls._playwright = None

# --------------------------------------------------
# Tools
# --------------------------------------------------

@mcp.tool()
async def fill_registration_form(
    username: str,
    email: str,
    password: str,
    confirm_password: str,
    country: str,
    url: str = "http://localhost:5173/register"
) -> Dict:
    """
    Opens the registration page, fills the form with provided data, and clicks submit.
    
    Args:
        username: Username for registration
        email: Email address for registration
        password: Password for registration
        confirm_password: Confirm password (should match password)
        country: Country for registration
        url: Registration page URL (default: http://localhost:5173/register)
    
    Returns:
        Dictionary with success status and message
    """
    browser = None
    page = None
    
    try:
        # Get browser instance
        browser = await PlaywrightBrowser.get_browser()
        page = await browser.new_page()
        
        # Navigate to the registration page
        await page.goto(url, wait_until="networkidle", timeout=30000)
        
        # Wait for the page to be fully loaded
        await page.wait_for_load_state("domcontentloaded")
        
        # Fill the form fields
        # Adjust selectors based on your actual form structure
        # Common patterns: by id, name, placeholder, or label
        
        # Try to find username field (adjust selector as needed)
        username_selectors = [
            'input[name="username"]',
            'input[id="username"]',
            'input[placeholder*="username" i]',
            'input[type="text"]'
        ]
        for selector in username_selectors:
            try:
                if await page.locator(selector).count() > 0:
                    await page.fill(selector, username)
                    break
            except:
                continue
        
        # Try to find email field
        email_selectors = [
            'input[name="email"]',
            'input[id="email"]',
            'input[type="email"]',
            'input[placeholder*="email" i]'
        ]
        for selector in email_selectors:
            try:
                if await page.locator(selector).count() > 0:
                    await page.fill(selector, email)
                    break
            except:
                continue
        
        # Try to find password field
        password_selectors = [
            'input[name="password"]',
            'input[id="password"]',
            'input[type="password"]:not([name*="confirm"])'
        ]
        for selector in password_selectors:
            try:
                if await page.locator(selector).count() > 0:
                    await page.fill(selector, password)
                    break
            except:
                continue
        
        # Try to find confirm password field
        confirm_password_selectors = [
            'input[name="confirmPassword"]',
            'input[name="confirm_password"]',
            'input[id="confirmPassword"]',
            'input[id="confirm_password"]',
            'input[placeholder*="confirm" i][type="password"]'
        ]
        for selector in confirm_password_selectors:
            try:
                if await page.locator(selector).count() > 0:
                    await page.fill(selector, confirm_password)
                    break
            except:
                continue
        
        # Try to find country field
        country_selectors = [
            'select[name="country"]',
            'select[id="country"]',
            'input[name="country"]',
            'input[id="country"]',
            'input[placeholder*="country" i]'
        ]
        for selector in country_selectors:
            try:
                if await page.locator(selector).count() > 0:
                    # Check if it's a select element or input
                    element = page.locator(selector).first
                    tag_name = await element.evaluate('el => el.tagName.toLowerCase()')
                    
                    if tag_name == 'select':
                        # For select/dropdown, use select_option
                        await page.select_option(selector, country)
                    else:
                        # For input field, use fill
                        await page.fill(selector, country)
                    break
            except:
                continue
        
        # Small delay to ensure all fields are filled
        await asyncio.sleep(0.5)
        
        # Click submit button
        submit_selectors = [
            'button[type="submit"]',
            'input[type="submit"]',
            'button:has-text("Submit")',
            'button:has-text("Register")',
            'button:has-text("Sign up")'
        ]
        
        submit_clicked = False
        for selector in submit_selectors:
            try:
                if await page.locator(selector).count() > 0:
                    await page.click(selector)
                    submit_clicked = True
                    break
            except:
                continue
        
        if not submit_clicked:
            return {
                "success": False,
                "message": "Submit button not found. Please check the form structure."
            }
        
        # Wait a bit to see the result
        await asyncio.sleep(2)
        
        # Get the current URL to check if navigation occurred
        current_url = page.url
        
        # Keep the page open for inspection
        # Note: The page will be closed when the context manager exits
        # but the browser remains open for other operations
        
        return {
            "success": True,
            "message": f"Form submitted successfully. Current URL: {current_url}",
            "data": {
                "username": username,
                "email": email,
                "country": country,
                "final_url": current_url
            }
        }
        
    except Exception as e:
        return {
            "success": False,
            "message": f"Error during form submission: {str(e)}",
            "error": str(e)
        }
    
    finally:
        # Close the page but keep browser open
        if page:
            await page.close()


@mcp.tool()
async def close_playwright_browser() -> Dict:
    """
    Close the Playwright browser instance.
    Use this when you're done with automation tasks.
    """
    try:
        await PlaywrightBrowser.close_browser()
        return {
            "success": True,
            "message": "Browser closed successfully"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Error closing browser: {str(e)}"
        }

# --------------------------------------------------
# Run server
# --------------------------------------------------

if __name__ == "__main__":
    mcp.run(transport='stdio')
