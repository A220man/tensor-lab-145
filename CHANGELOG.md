# Changelog

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.1 — bugfix checkpoint

- Fixed `analyze_source_path()` command generation to properly include function arguments as CLI parameters. The previous `option_params` check filtered argument names based on patterns like `"option"` or `"--option"`, which never matched actual Python function argument names (e.g., `name`, `count`). The fix simplifies command generation to include all function arguments as CLI parameters.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.1 — bugfix checkpoint

- Fixed `is_cli_decorator()` to properly handle `@click.option` decorator consistently with `is_click_option_decorator()`
- Added `test_is_cli_decorator_and_is_click_option_decorator()` test to verify CLI decorator detection across various decorator patterns
- Updated `is_cli_decorator()` to check module prefix before matching `option` attribute, preventing false positives for bare `@option`

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

- Fixed `get_click_option_name()` to handle bare `@option` decorator consistently with `is_click_option_decorator()`

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.2 — bugfix checkpoint

- Fixed `get_click_option_name()` to properly handle `@click.option` decorators without parentheses
- Added support for extracting option names from `@click.option("--name")` and `@option("--name")` decorators
- Updated `analyze_python_file()` to include click option parameters in generated CLI commands
- All existing tests pass (2/2)

## 1.6.1 — CLI generation fix

- Fixed `get_click_option_name()` to properly handle `@click.option` decorators without parentheses
- Added support for extracting option names from `@click.option("--name")` and `@option("--name")` decorators
- Updated `analyze_python_file()` to include click option parameters in generated CLI commands
- All existing tests pass (2/2)

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Completed

- **project-init**: FastAPI + React skeleton with health endpoint and API proxy
  - Backend runs on port 8000 (FastAPI + Uvicorn)
  - Frontend runs on port 3000 (React + Vite)
  - `/health` endpoint returns 200 with service status
  - Frontend proxies `/health` and `/api/*` to backend
  - Basic test coverage for health and analyze endpoints
