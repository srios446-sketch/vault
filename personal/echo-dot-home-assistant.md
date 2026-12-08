# Echo Dot → Home Assistant (echo-dot-assist)
Enlace: https://github.com/Gamer92000/echo-dot-assist
Guardado 2026-12-08. Clasificado en personal (casa inteligente).

## Su equipo
- Sebastian tiene un **Echo Dot 3.ª gen modelo C78MP8** (versión 2019-2020, nombre interno `crumpet`).
- **Hoy NO es compatible** con el proyecto (MODELS.md lo marca ❌, "no known exploit yet").

## Qué es
Convierte un Echo viejo de Amazon en satélite de voz de **Home Assistant**. Quita el cliente de Alexa,
conserva los micrófonos y la palabra de activación de Amazon, y bloquea al Echo para que no hable con Amazon.
Extras: música multiroom con Music Assistant, bocina y proxy Bluetooth, página de ajustes en el propio Echo.

## Modelos
- Probados (1 unidad por modelo): Echo Dot 2.ª gen (2016), **Echo Dot 3.ª gen 2018 (D9N29T)**, Echo 2.ª gen,
  Echo Input, Echo Show 5 y 8 (1.ª y 2.ª gen).
- Solo instalación manual (experimental): Echo Dot 4.ª y 5.ª gen, Echo 4.ª gen.
- NO soportados: Dot 3 de 2019-2020 (C78MP8) y Dot 3 con reloj (36EBT3).
- El modelo se ve en la etiqueta de abajo del Echo.

## Qué se necesita
- Home Assistant funcionando con Assist (voz a texto, agente, texto a voz).
- PC con **Linux nativo** (no Mac, VM ni WSL). Cable USB; algunos modelos piden abrir y **soldar**.
- Wi-Fi WPA2 sin portal cautivo.
- No configurar el Echo con la app de Alexa (no debe actualizarse).

## Riesgos
- Borra el Echo y puede **dejarlo inservible** (brick). Sin garantía ni soporte.
- El propio autor dice que el código lo escribió una IA y no está auditado.
- Un error en el firewall podría dejarlo abierto en la red.

## Estado del proyecto
~1.8k estrellas, actividad reciente (nov 2026), licencia MIT. Joven y experimental.

## Por qué el C78MP8 no funciona (revisado 2026-12-08)
- No hay forma pública de desbloquearlo. El proyecto solo porta modelos con desbloqueo público.
- Mismo chip que el modelo compatible (MT8516), pero usa memoria NAND en vez de eMMC y otro arranque.
  Las herramientas del modelo 2018 no le sirven.
- El autor (13-nov-2026): las unidades nuevas traen un preloader de 2023 que no es vulnerable.
- Issue abierto de seguimiento: https://github.com/Gamer92000/echo-dot-assist/issues/135
  Algunos usuarios reportan avances en 1 o 2 unidades (sin respaldo del proyecto). Riesgo de dañar
  el equipo de forma permanente con ciertos preloaders.

## Alternativas
1. Esperar a que salga un desbloqueo público y revisar el issue #135 de vez en cuando.
2. Conseguir un Echo Dot 3 de 2018 (**D9N29T**), que sí es compatible (usado, barato).
3. Usar hardware hecho para Home Assistant (p. ej. Home Assistant Voice) en lugar de un Echo.

## Por confirmar con Sebastian
- ¿Tiene Home Assistant funcionando?
- ¿Qué quiere lograr: quitar Alexa, controlar la casa por voz, o solo curiosidad?
