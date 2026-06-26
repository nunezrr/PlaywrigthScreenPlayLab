# language: es
Característica: Pago de facturas

Antecedentes:
  Dado el usuario se encuentra en la página de login de ParaBank
  Cuando ingresa el usuario "john" y la contraseña "demo"
  Entonces el sistema muestra el dashboard de la cuenta

@pago_facturas
Escenario: Pagar una factura exitosamente
  Cuando el usuario navega a la opción "Bill Pay"
  Y completa los datos del beneficiario
  Y ingresa el monto de la factura "50"
  Y confirma el pago
  Entonces el sistema muestra el mensaje de pago exitoso