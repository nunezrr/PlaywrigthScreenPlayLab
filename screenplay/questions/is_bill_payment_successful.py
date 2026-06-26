import allure

class IsBillPaymentSuccessful:
    """Question: Did the bill payment complete successfully?"""

    def answered_by(self, actor) -> bool:
        with allure.step("Check if bill payment was successful"):
            return actor.ability.page.is_visible("text=Bill Payment Complete")