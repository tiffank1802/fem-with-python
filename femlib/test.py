from .ifem import test_solve_system
test_solve_system()
try:
    from ..apps import test_uniform_bar
    test_uniform_bar()
except ImportError:
    pass

