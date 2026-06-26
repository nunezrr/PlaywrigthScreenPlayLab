"""Step definitions for bill payment feature."""

import allure
from pytest_bdd import when, then, parsers

from screenplay.actors.actor import Actor
from screenplay.interactions.navigate_to import NavigateTo
from screenplay.tasks.pay_bill import PayBill
from screenplay.questions.is_bill_payment_successful import IsBillPaymentSuccessful

# Estado compartido entre steps
_bill_state: dict = {}

@allure.feature("Pago de Facturas")
@when(parsers.parse('el usuario navega a la opción "{option}"'))
def navigate_to_bill_pay(actor: Actor, option: str):
    """Navigate to the Bill Pay page."""
    actor.attempts_to(NavigateTo("billpay.htm"))

@when("completa los datos del beneficiario")
def fill_payee_data(actor: Actor):
    """Fill payee information with test data."""
    _bill_state["payee_data"] = {
        "name": "Test Payee",
        "address": "123 Main St",
        "city": "Springfield",
        "state": "IL",
        "zip_code": "62701",
        "phone": "5551234567",
        "account_number": "12345",
    }

@when(parsers.parse('ingresa el monto de la factura "{amount}"'))
def enter_bill_amount(actor: Actor, amount: str):
    """Store the bill amount."""
    _bill_state["amount"] = amount

@when("confirma el pago")
def confirm_payment(actor: Actor):
    """Execute the bill payment task."""
    actor.attempts_to(
        PayBill(_bill_state["payee_data"], _bill_state["amount"])
    )

@then("el sistema muestra el mensaje de pago exitoso")
def verify_payment_success(actor: Actor):
    """Verify bill payment was successful."""
    assert actor.asks_about(IsBillPaymentSuccessful()), (
        "Expected bill payment success message was not displayed."
    )