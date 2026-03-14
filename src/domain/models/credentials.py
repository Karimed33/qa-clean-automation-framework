from dataclasses import dataclass


@dataclass(frozen=True)
class Credentials:
    """
    Modelo de dominio que representa las credenciales de un usuario.

    Este objeto pertenece a la capa Domain y se utiliza para transportar
    la información necesaria para realizar un login en el sistema.

    En lugar de pasar usuario y contraseña como strings separados,
    utilizamos un objeto que encapsula ambos valores.

    Esto permite:
    - mejorar la claridad del código
    - evitar errores al pasar parámetros
    - mantener coherencia en todo el framework
    """

    # nombre de usuario utilizado para autenticarse
    username: str

    # contraseña del usuario
    password: str