import json
import time
from typing import Dict, Any, List, Optional, Union
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright, Page, Locator
except ImportError:
    raise ImportError("playwright is required. Install with: uv pip install --system playwright")

from controller import MouseKeyboardController


class BrowserController:
    def __init__(self, headless: bool = False):
        self.headless = headless
        self.page: Optional[Page] = None
        self.playwright = None
        self.browser = None
        self.controller = MouseKeyboardController()

        self.action_handlers = {
            "browser_open": self._browser_open,
            "browser_navigate": self._browser_navigate,
            "browser_click": self._browser_click,
            "browser_fill": self._browser_fill,
            "browser_select": self._browser_select,
            "browser_check": self._browser_check,
            "browser_uncheck": self._browser_uncheck,
            "browser_press": self._browser_press,
            "browser_submit": self._browser_submit,
            "browser_wait_for_selector": self._browser_wait_for_selector,
            "browser_wait": self._browser_wait,
            "browser_screenshot": self._browser_screenshot,
            "browser_get_text": self._browser_get_text,
            "browser_get_value": self._browser_get_value,
            "browser_switch_to_frame": self._browser_switch_to_frame,
            "browser_switch_to_default": self._browser_switch_to_default,
            "mouse_move": self._mouse_move,
            "mouse_click": self._mouse_click,
            "key_press": self._key_press,
            "key_combo": self._key_combo,
            "wait": self._wait,
        }

    def start(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=self.headless)
        self.page = self.browser.new_page()
        return self

    def stop(self):
        if self.page:
            self.page.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()

    def __enter__(self):
        return self.start()

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.stop()

    def execute_from_json_file(self, json_path: str) -> Dict[str, Any]:
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return self.execute_from_json(data)

    def execute_from_json(self, data: Dict[str, Any]) -> Dict[str, Any]:
        results = []
        success = True

        actions = data.get("actions", [])
        for i, action in enumerate(actions):
            action_type = action.get("type")
            params = action.get("params", {})

            if action_type not in self.action_handlers:
                result = {
                    "index": i,
                    "type": action_type,
                    "success": False,
                    "error": f"Unknown action type: {action_type}"
                }
                results.append(result)
                success = False
                continue

            try:
                self.action_handlers[action_type](params)
                result = {
                    "index": i,
                    "type": action_type,
                    "success": True,
                    "params": params
                }
                results.append(result)
            except Exception as e:
                result = {
                    "index": i,
                    "type": action_type,
                    "success": False,
                    "error": str(e)
                }
                results.append(result)
                success = False

        return {
            "success": success,
            "total_actions": len(actions),
            "results": results
        }

    def _get_selector(self, params: Dict[str, Any]) -> tuple[str, str]:
        selector_type = params.get("selector_type", "css")
        selector = params.get("selector", "")
        return selector_type, selector

    def _get_locator(self, params: Dict[str, Any]) -> Locator:
        selector_type, selector = self._get_selector(params)
        if selector_type == "xpath":
            return self.page.locator(f"xpath={selector}")
        elif selector_type == "name":
            return self.page.locator(f"[name='{selector}']")
        elif selector_type == "id":
            return self.page.locator(f"#{selector}")
        elif selector_type == "text":
            return self.page.locator(f"text={selector}")
        elif selector_type == "role":
            role = params.get("role", "")
            name = params.get("name", "")
            return self.page.get_by_role(role, name=name)
        else:
            return self.page.locator(selector)

    def _browser_open(self, params: Dict[str, Any]) -> None:
        url = params.get("url", "")
        if not self.page:
            raise RuntimeError("Browser not started. Call start() first.")
        self.page.goto(url)
        if params.get("wait_load", True):
            self.page.wait_for_load_state("networkidle")

    def _browser_navigate(self, params: Dict[str, Any]) -> None:
        url = params.get("url", "")
        if not self.page:
            raise RuntimeError("Browser not started. Call start() first.")
        self.page.goto(url)
        self.page.wait_for_load_state("networkidle")

    def _browser_click(self, params: Dict[str, Any]) -> None:
        locator = self._get_locator(params)
        if params.get("wait_visible", True):
            locator.wait_for(state="visible")
        timeout = params.get("timeout", 30000)
        locator.click(timeout=timeout)

    def _browser_fill(self, params: Dict[str, Any]) -> None:
        value = params.get("value", "")
        locator = self._get_locator(params)
        if params.get("wait_visible", True):
            locator.wait_for(state="visible")
        timeout = params.get("timeout", 30000)
        if params.get("clear_first", True):
            locator.fill("")
        locator.fill(value, timeout=timeout)

    def _browser_select(self, params: Dict[str, Any]) -> None:
        value = params.get("value", "")
        locator = self._get_locator(params)
        if params.get("wait_visible", True):
            locator.wait_for(state="visible")
        timeout = params.get("timeout", 30000)
        locator.select_option(value, timeout=timeout)

    def _browser_check(self, params: Dict[str, Any]) -> None:
        locator = self._get_locator(params)
        if params.get("wait_visible", True):
            locator.wait_for(state="visible")
        timeout = params.get("timeout", 30000)
        locator.check(timeout=timeout)

    def _browser_uncheck(self, params: Dict[str, Any]) -> None:
        locator = self._get_locator(params)
        if params.get("wait_visible", True):
            locator.wait_for(state="visible")
        timeout = params.get("timeout", 30000)
        locator.uncheck(timeout=timeout)

    def _browser_press(self, params: Dict[str, Any]) -> None:
        key = params.get("key", "")
        locator = self._get_locator(params)
        if params.get("wait_visible", True):
            locator.wait_for(state="visible")
        timeout = params.get("timeout", 30000)
        locator.press(key, timeout=timeout)

    def _browser_submit(self, params: Dict[str, Any]) -> None:
        locator = self._get_locator(params)
        if params.get("wait_visible", True):
            locator.wait_for(state="visible")
        timeout = params.get("timeout", 30000)
        locator.click(timeout=timeout)

    def _browser_wait_for_selector(self, params: Dict[str, Any]) -> None:
        locator = self._get_locator(params)
        state = params.get("state", "visible")
        timeout = params.get("timeout", 30000)
        locator.wait_for(state=state, timeout=timeout)

    def _browser_wait(self, params: Dict[str, Any]) -> None:
        seconds = params.get("seconds", 1)
        self.page.wait_for_timeout(seconds * 1000)

    def _browser_screenshot(self, params: Dict[str, Any]) -> None:
        path = params.get("path", "screenshot.png")
        full_page = params.get("full_page", False)
        self.page.screenshot(path=path, full_page=full_page)

    def _browser_get_text(self, params: Dict[str, Any]) -> str:
        locator = self._get_locator(params)
        return locator.text_content() or ""

    def _browser_get_value(self, params: Dict[str, Any]) -> str:
        locator = self._get_locator(params)
        return locator.input_value() or ""

    def _browser_switch_to_frame(self, params: Dict[str, Any]) -> None:
        selector_type = params.get("selector_type", "css")
        selector = params.get("selector", "")
        if selector_type == "xpath":
            frame = self.page.frame(f"xpath={selector}")
        elif selector_type == "name":
            frame = self.page.frame(name=selector)
        else:
            frame = self.page.frame(selector)
        if frame is None:
            raise RuntimeError(f"Frame not found: {selector}")

    def _browser_switch_to_default(self, params: Dict[str, Any]) -> None:
        pass

    def _mouse_move(self, params: Dict[str, Any]) -> None:
        self.controller._mouse_move(params)

    def _mouse_click(self, params: Dict[str, Any]) -> None:
        self.controller._mouse_click(params)

    def _key_press(self, params: Dict[str, Any]) -> None:
        if self.page:
            key = params.get("key", "")
            self.page.keyboard.press(key)
        else:
            self.controller._key_press(params)

    def _key_combo(self, params: Dict[str, Any]) -> None:
        keys = params.get("keys", [])
        if self.page and keys:
            self.page.keyboard.press("+".join(keys))
        else:
            self.controller._key_combo(params)

    def _wait(self, params: Dict[str, Any]) -> None:
        seconds = params.get("seconds", 1)
        time.sleep(seconds)


def generate_form_fill_json(url: str, form_data: Dict[str, Any],
                            submit_selector: Optional[Dict] = None) -> str:
    actions = [{"type": "browser_open", "params": {"url": url, "wait_load": True}}]

    for field_name, field_info in form_data.items():
        if isinstance(field_info, dict):
            selector = field_info.get("selector", "")
            selector_type = field_info.get("selector_type", "css")
            value = field_info.get("value", "")
            action_type = field_info.get("action", "fill")
        else:
            selector = field_name
            selector_type = "name"
            value = field_info
            action_type = "fill"

        actions.append({
            "type": f"browser_{action_type}",
            "params": {
                "selector": selector,
                "selector_type": selector_type,
                "value": value
            }
        })

    if submit_selector:
        actions.append({
            "type": "browser_click",
            "params": submit_selector
        })

    return json.dumps({"actions": actions}, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    import sys

    keep_open = "--keep-open" in sys.argv or "-k" in sys.argv

    argv = [a for a in sys.argv if a not in ("--keep-open", "-k")]
    if len(argv) < 2:
        print("Usage: python browser_controller.py <json_file> [-k|--keep-open]")
        print("  -k, --keep-open: Keep browser open after execution")
        sys.exit(1)

    json_path = argv[1]
    if not Path(json_path).exists():
        print(f"Error: File not found: {json_path}")
        sys.exit(1)

    controller = BrowserController(headless=False)
    controller.start()

    try:
        print(f"Executing actions from: {json_path}")
        result = controller.execute_from_json_file(json_path)

        print(f"\nExecution Result:")
        print(f"  Success: {result['success']}")
        print(f"  Total Actions: {result['total_actions']}")
        for r in result['results']:
            status = "✓" if r['success'] else "✗"
            print(f"  {status} [{r['index']}] {r['type']} - {r.get('error', 'OK')}")

        if keep_open:
            print("\nBrowser is kept open. Press Ctrl+C to exit.")
            import time
            while True:
                time.sleep(1)
    except KeyboardInterrupt:
        print("\nExiting...")
    finally:
        controller.stop()