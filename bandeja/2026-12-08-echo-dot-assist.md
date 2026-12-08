# echo-dot-assist (enlace guardado 2026-12-08)
Enlace: https://github.com/Gamer92000/echo-dot-assist
Llegó sin contexto. Pendiente de clasificar: probablemente proyecto personal / casa inteligente.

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

## Por confirmar con Sebastian
- ¿Para qué lo guardó? ¿Tiene un Echo y cuál modelo? ¿Tiene Home Assistant?
