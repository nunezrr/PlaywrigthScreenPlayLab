import allure
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from screenplay.interactions.fill_field import FillField
from screenplay.interactions.click_element import ClickElement

class PayBill:
    """Task to pay a bill on ParaBank."""

    PAYEE_NAME = "input[name='payee.name']"
    PAYEE_ADDRESS = "input[name='payee.address.street']"
    PAYEE_CITY = "input[name='payee.address.city']"
    PAYEE_STATE = "input[name='payee.address.state']"
    PAYEE_ZIP = "input[name='payee.address.zipCode']"
    PAYEE_PHONE = "input[name='payee.phoneNumber']"
    PAYEE_ACCOUNT = "input[name='payee.accountNumber']"
    VERIFY_ACCOUNT = "input[name='verifyAccount']"
    AMOUNT_INPUT = "input[name='amount']"
    SEND_PAYMENT_BUTTON = "input[value='Send Payment']"
    SUCCESS_MESSAGE = "text=Bill Payment Complete"

    def __init__(self, payee_data: dict, amount: str):
        self._payee_data = payee_data
        self._amount = amount

    def perform_as(self, actor) -> None:
        with allure.step(f"Pay bill of ${self._amount} to {self._payee_data.get('name', 'payee')}"):
            actor.attempts_to(
                FillField(self.PAYEE_NAME, self._payee_data["name"]),
                FillField(self.PAYEE_ADDRESS, self._payee_data["address"]),
                FillField(self.PAYEE_CITY, self._payee_data["city"]),
                FillField(self.PAYEE_STATE, self._payee_data["state"]),
                FillField(self.PAYEE_ZIP, self._payee_data["zip_code"]),
                FillField(self.PAYEE_PHONE, self._payee_data["phone"]),
                FillField(self.PAYEE_ACCOUNT, self._payee_data["account_number"]),
                FillField(self.VERIFY_ACCOUNT, self._payee_data["account_number"]),
                FillField(self.AMOUNT_INPUT, self._amount),
                ClickElement(self.SEND_PAYMENT_BUTTON),
            )
            try:
                actor.ability.page.wait_for_selector(
                    self.SUCCESS_MESSAGE, timeout=10000
                )
            except PlaywrightTimeoutError:
                raise TimeoutError(
                    f"Bill payment confirmation not received within 10s. "
                    f"URL: '{actor.ability.page.url}'"
                )