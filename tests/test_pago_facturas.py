"""Test module for bill payment scenarios."""
from pytest_bdd import scenarios

# Import step definitions so pytest-bdd can discover them
from steps.login_steps import *  # noqa: F401, F403
from steps.pago_facturas_steps import *  # noqa: F401, F403

# Load all scenarios from the feature file
scenarios("pago_facturas.feature")