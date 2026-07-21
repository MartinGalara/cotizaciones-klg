# Modulos tipicos KLG

Baseline de rangos historicos. El subagent los usa como referencia y ajusta segun cada RFP. Se enriquece con `/aprender` tras cada estimacion firme.

## Autenticacion y autorizacion

- **Login basico (usuario/pass)**: 16–32 h · backend-sr
- **Login SSO (OAuth/SAML)**: 24–48 h · backend-sr
- **MFA (TOTP o SMS)**: 16–24 h · backend-sr
- **RBAC (roles y permisos)**: 24–48 h · backend-sr
- **Reset password + verificacion mail**: 8–16 h · backend-ssr

## CRUD de entidades

- **CRUD simple con validaciones (por entidad)**: 12–24 h · backend-ssr
- **CRUD con audit trail**: 20–40 h · backend-sr
- **Bulk operations + import CSV**: 24–48 h · backend-ssr

## Dashboards y visualizaciones

- **Dashboard con 4-6 widgets**: 40–80 h · frontend-ssr
- **Grafico interactivo (Recharts / ECharts)**: 8–16 h · frontend-ssr
- **Filtros combinados con URL sync**: 16–32 h · frontend-ssr

## Reportes y exports

- **Export a CSV / XLSX**: 8–16 h · backend-ssr
- **Reporte PDF con template**: 16–32 h · backend-sr
- **Reporte parametrizado con schedule**: 32–64 h · backend-sr

## Integraciones

- **REST API cliente (proveedor documentado)**: 16–32 h · backend-ssr
- **REST API cliente (documentacion pobre)**: 40–80 h · backend-sr
- **Webhooks salientes con reintento**: 16–32 h · backend-sr
- **SFTP / colas SQS / equivalentes**: 24–48 h · backend-sr

## Notificaciones

- **Email transaccional (SES / SendGrid)**: 16–24 h · backend-ssr
- **Push (mobile / web)**: 24–48 h · backend-sr
- **In-app notifications**: 24–40 h · fullstack-ssr

## Infraestructura y despliegue

- **CI/CD basico (GitHub Actions + entorno)**: 16–32 h · devops
- **Terraform inicial (AWS/GCP)**: 40–80 h · devops
- **Ambientes multiples (dev/qa/prod)**: 24–40 h · devops

## Testing y QA

- **Unit tests (paralelo al desarrollo)**: 20 % del esfuerzo del modulo
- **E2E tests (Playwright / Cypress) para flujos criticos**: 40–80 h · qa
- **Setup fixtures + seed data**: 16–24 h · qa

## Overhead recurrente por proyecto

- **Setup inicial + estructura + docs**: 24–40 h · fullstack-sr
- **Reuniones + refinamientos + demos**: ~15 % del esfuerzo total
- **PM + coordinacion**: ~10 % del esfuerzo total (rate KLG unico se aplica igual)
