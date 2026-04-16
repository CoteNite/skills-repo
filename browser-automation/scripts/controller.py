import json
import time
import pyautogui
from pathlib import Path
from typing import Dict, Any, List

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.05


class MouseKeyboardController:
    def __init__(self):
        self.action_handlers = {
            "mouse_move": self._mouse_move,
            "mouse_click": self._mouse_click,
            "mouse_double_click": self._mouse_double_click,
            "mouse_right_click": self._mouse_right_click,
            "mouse_down": self._mouse_down,
            "mouse_up": self._mouse_up,
            "key_press": self._key_press,
            "key_combo": self._key_combo,
            "type_text": self._type_text,
            "wait": self._wait,
        }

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

    def _mouse_move(self, params: Dict[str, Any]) -> None:
        x = params.get("x", 0)
        y = params.get("y", 0)
        duration = params.get("duration", 0)
        pyautogui.moveTo(x, y, duration=duration)

    def _mouse_click(self, params: Dict[str, Any]) -> None:
        button = params.get("button", "left")
        pyautogui.click(button=button)

    def _mouse_double_click(self, params: Dict[str, Any]) -> None:
        button = params.get("button", "left")
        pyautogui.doubleClick(button=button)

    def _mouse_right_click(self, params: Dict[str, Any]) -> None:
        pyautogui.rightClick()

    def _mouse_down(self, params: Dict[str, Any]) -> None:
        button = params.get("button", "left")
        pyautogui.mouseDown(button=button)

    def _mouse_up(self, params: Dict[str, Any]) -> None:
        button = params.get("button", "left")
        pyautogui.mouseUp(button=button)

    def _key_press(self, params: Dict[str, Any]) -> None:
        key = params.get("key", "")
        pyautogui.press(key)

    def _key_combo(self, params: Dict[str, Any]) -> None:
        keys = params.get("keys", [])
        if keys:
            pyautogui.hotkey(*keys)

    def _type_text(self, params: Dict[str, Any]) -> None:
        text = params.get("text", "")
        interval = params.get("interval", 0)
        pyautogui.write(text, interval=interval)

    def _wait(self, params: Dict[str, Any]) -> None:
        seconds = params.get("seconds", 1)
        time.sleep(seconds)


def generate_control_json(actions: List[Dict[str, Any]]) -> str:
    data = {"actions": actions}
    return json.dumps(data, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python controller.py <json_file>")
        print("Example: python controller.py example.json")
        sys.exit(1)

    json_path = sys.argv[1]
    if not Path(json_path).exists():
        print(f"Error: File not found: {json_path}")
        sys.exit(1)

    controller = MouseKeyboardController()
    print(f"Executing actions from: {json_path}")
    result = controller.execute_from_json_file(json_path)

    print(f"\nExecution Result:")
    print(f"  Success: {result['success']}")
    print(f"  Total Actions: {result['total_actions']}")
    for r in result['results']:
        status = "✓" if r['success'] else "✗"
        print(f"  {status} [{r['index']}] {r['type']} - {r.get('error', 'OK')}")