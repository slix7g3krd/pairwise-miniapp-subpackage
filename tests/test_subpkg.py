import pytest
import web.subpkg as mod

CASES = [
    ("spk_preload_deps", (1,)),
    ("spk_page_cache", (1,)),
    ("spk_route_params", (1,)),
    ("spk_retry_fallback", (1,)),
    ("spk_update_prompt", (1,)),
    ("spk_path_check", (1,)),
    ("load_subpkg", (1,)),
    ("build_subpkg", (1,)),
    ("render_subpkg", (1,)),
    ("validate_subpkg", (1,)),
    ("metrics_subpkg", (1,)),
    ("audit_subpkg", (1,)),
    ("fallback_subpkg", (1,)),
    ("determinism_subpkg", (1,)),
    ("replay_subpkg", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
