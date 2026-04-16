---
name: "browser-automation"
description: "Automate browser actions (fill forms, click, navigate) via JSON control flow. Invoke when user wants to automate web interactions, fill forms automatically, or control browser programmatically."
---

# Browser Automation Skill

Control browser actions through JSON-defined workflows. LLM generates JSON control flow → Python executes browser automation.

## Quick Start

```bash
# Install dependencies
uv pip install --system playwright
playwright install chromium

# Run automation
python browser_controller.py <json_file> [-k|--keep-open]
```

## Architecture

```
User Request → LLM generates JSON → browser_controller.py executes → Browser actions
```

## JSON Control Flow Format

```json
{
  "actions": [
    {
      "type": "action_type",
      "params": {
        "param1": "value1",
        "param2": "value2"
      }
    }
  ]
}
```

## Supported Actions

### Navigation
| Action | Description | Key Params |
|--------|-------------|------------|
| `browser_open` | Open URL | `url`, `wait_load` (bool) |
| `browser_navigate` | Navigate to URL | `url` |

### Form Interactions
| Action | Description | Key Params |
|--------|-------------|------------|
| `browser_fill` | Fill input field | `selector`, `selector_type`, `value`, `clear_first` (bool) |
| `browser_click` | Click element | `selector`, `selector_type`, `wait_visible` (bool) |
| `browser_select` | Select dropdown option | `selector`, `selector_type`, `value` |
| `browser_check` | Check checkbox/radio | `selector`, `selector_type` |
| `browser_uncheck` | Uncheck checkbox | `selector`, `selector_type` |
| `browser_press` | Press key | `selector`, `selector_type`, `key` |
| `browser_submit` | Submit form | `selector`, `selector_type` |

### Waiting & Utility
| Action | Description | Key Params |
|--------|-------------|------------|
| `browser_wait` | Wait time | `seconds` |
| `browser_wait_for_selector` | Wait for element | `selector`, `selector_type`, `state`, `timeout` |
| `browser_screenshot` | Take screenshot | `path`, `full_page` (bool) |
| `browser_get_text` | Get element text | `selector`, `selector_type` |
| `browser_get_value` | Get input value | `selector`, `selector_type` |

### Frame/Window
| Action | Description | Key Params |
|--------|-------------|------------|
| `browser_switch_to_frame` | Switch to iframe | `selector`, `selector_type` |
| `browser_switch_to_default` | Return to main frame | (none) |

## Selector Types

| Type | Example | Usage |
|------|---------|-------|
| `css` (default) | `"#username"`, `"input[name=email]"` | Standard CSS selectors |
| `xpath` | `"//input[@name='email']"` | XPath expressions |
| `name` | `"email"` | Elements by name attribute |
| `id` | `"submit-btn"` | Elements by ID |
| `text` | `"Click here"` | Elements containing text |
| `role` | `"button"`, with `name` param | ARIA role with accessible name |

## Example JSON

**Login Form:**
```json
{
  "actions": [
    {"type": "browser_open", "params": {"url": "https://example.com/login", "wait_load": true}},
    {"type": "browser_fill", "params": {"selector": "input[name=email]", "selector_type": "name", "value": "user@test.com"}},
    {"type": "browser_fill", "params": {"selector": "input[name=password]", "selector_type": "name", "value": "password123"}},
    {"type": "browser_click", "params": {"selector": "button[type=submit]", "selector_type": "css"}}
  ]
}
```

**Todo App:**
```json
{
  "actions": [
    {"type": "browser_open", "params": {"url": "https://demo.playwright.dev/todomvc/"}},
    {"type": "browser_fill", "params": {"selector": "input.new-todo", "value": "New todo item"}},
    {"type": "browser_press", "params": {"selector": "input.new-todo", "key": "Enter"}},
    {"type": "browser_screenshot", "params": {"path": "result.png"}}
  ]
}
```

## Files

- **browser_controller.py** - Main controller script
- **controller.py** - Mouse/keyboard controller (fallback)
- **scripts/run_automation.py** - Helper to run JSON files

## Usage Pattern

1. User describes what they want to automate in natural language
2. LLM generates appropriate JSON control flow based on this skill
3. User runs: `python browser_controller.py generated.json`
4. Browser automates the workflow

## Key Parameters

- `wait_load`: Wait for network idle after page load (default: true)
- `wait_visible`: Wait for element to be visible before action (default: true)
- `clear_first`: Clear input before filling (default: true)
- `timeout`: Action timeout in ms (default: 30000)
- `-k` flag: Keep browser open after execution completes