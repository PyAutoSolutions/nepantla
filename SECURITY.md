# Seguridad

Nepantla todavía es un prototipo con audio de prueba y no se usa con
pacientes. Aun así, si encuentras un problema de seguridad o de privacidad,
avisa **sin publicarlo**:

1. En GitHub, entra a la pestaña **Security** de este repositorio y usa
   **Report a vulnerability** (es un reporte privado).
2. Cuenta qué encontraste, cómo reproducirlo y qué podría pasar.

No abras un *issue* público con los detalles.

Lo que más importa:

- cualquier forma de sacar del teléfono datos de una consulta;
- ligar los conteos de uso (`/api/usage`) con una persona o un teléfono;
- entrar al estudio de grabación sin un enlace válido, o saltarse la doble
  revisión o la aprobación de los guardianes;
- que una voz retirada siga sonando después de que el teléfono se conecta.

Cómo protege la app esos datos: `docs/PRIVACY.md`.

*English:* please report security or privacy issues privately with GitHub's
"Report a vulnerability" button in the Security tab, not in a public issue.
