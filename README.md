# Generador Seguro de Contraseñas

**Proyecto Integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas

| | |
|---|---|
| **Integrante** | Danny Cordova (trabajo individual) |
| **Carrera** | Ingeniería en Inteligencia Artificial |
| **Asignatura** | Lógica de Programación |
| **Docente** | Ing. Mónica Patricia Salazar Tapia |
| **Institución** | Universidad Internacional del Ecuador (UIDE) |
| **Fecha** | 31 de diciembre de 2026 |
| **Lenguaje** | Python 3, sin librerías externas |
| **Video demostrativo** | [PEGAR AQUÍ EL ENLACE DEL VIDEO] |

## Contenido

1. [Introducción](#1-introducción)
2. [Descripción del problema](#2-descripción-del-problema)
3. [Objetivo y alcance](#3-objetivo-y-alcance)
4. [Cronograma](#4-cronograma)
5. [Diseño del sistema](#5-diseño-del-sistema)
6. [Funcionalidades](#6-funcionalidades)
7. [Cómo ejecutar el programa](#7-cómo-ejecutar-el-programa)
8. [Explicación del sistema](#8-explicación-del-sistema)
9. [Relación con los contenidos de la asignatura](#9-relación-con-los-contenidos-de-la-asignatura)
10. [Pruebas realizadas](#10-pruebas-realizadas)
11. [Reflexión sobre el impacto de la tecnología](#11-reflexión-sobre-el-impacto-de-la-tecnología)
12. [Referencias](#12-referencias)

## 1. Introducción

Hoy usamos contraseñas para casi todo: el correo, el banco, las redes sociales y la plataforma de la universidad. La tecnología nos facilita la vida, pero también nos obliga a proteger mucha información personal.

Este proyecto es un programa de consola en Python que genera contraseñas y frases seguras, evalúa la fortaleza de una contraseña y enseña buenas prácticas. Es la versión final del programa que se diseñó en el Autónomo 1 con casos de uso y una arquitectura en capas.

## 2. Descripción del problema

Muchas personas eligen contraseñas fáciles de recordar, y por eso también fáciles de adivinar. Según el estudio anual de NordPass, «123456» fue la contraseña más usada del mundo en 2025 (Montes, 2025). Otros errores comunes son repetir la misma clave en varias cuentas, usar datos personales y seguir patrones simples (INCIBE, 2019).

El diagrama de Ishikawa del Autónomo 1 resume las causas: [ver diagrama](diagramas/Ishikawa_problema.png).

**Necesidad específica:** una herramienta sencilla, gratuita y que funcione sin internet para crear contraseñas fuertes y entender por qué otras son débiles.

## 3. Objetivo y alcance

**Objetivo:** desarrollar un programa en Python que genere contraseñas seguras, evalúe su fortaleza y oriente al usuario, aplicando los contenidos de las cuatro unidades de la asignatura.

| El sistema sí hace | El sistema no hace |
|---|---|
| Genera contraseñas de 8 a 64 caracteres | No guarda contraseñas en archivos ni en internet |
| Genera frases de 5 a 10 palabras | No reemplaza a un gestor de contraseñas |
| Clasifica una contraseña como débil, media o fuerte | No comprueba si una contraseña ya fue filtrada |
| Muestra un historial mientras está abierto | No tiene interfaz gráfica |

## 4. Cronograma

Planificación de las 8 semanas del curso. También está en Excel: [cronograma.xlsx](cronograma.xlsx).

| Semana | Tema de la asignatura | Actividad del proyecto | Producto |
|---|---|---|---|
| 1 | U1 · Los problemas | Elegir el programa y analizar el problema | Seis pasos y diagrama de Ishikawa |
| 2 | U1 · Python y el entorno | Diseñar las funciones y la arquitectura | Casos de uso y arquitectura en capas |
| 3 | U2 · Manejo de datos | Definir variables, tipos de datos y límites | Capa de datos |
| 4 | U2 · Algoritmos y diagramas de flujo | Diseñar la lógica de cada función | Diagramas de flujo |
| 5 | U3 · Condicionales | Crear el repositorio y programar validaciones y niveles | Validación y evaluación |
| 6 | U3 · Bucles | Programar el menú y la generación | Menú y generador |
| 7 | U4 · Estructuras de datos y funciones | Organizar todo en funciones y completar las opciones | Programa completo |
| 8 | Integración de las 4 unidades | Probar, documentar y grabar el video | README, video y entrega |

## 5. Diseño del sistema

### Casos de uso

![Diagrama de casos de uso](diagramas/Casos_de_uso.png)

### Arquitectura en capas

![Diagrama de arquitectura](diagramas/Arquitectura_en_capas.png)

### Diagramas de flujo

Todos están en un solo PDF: [Diagramas_de_flujo.pdf](diagramas/Diagramas_de_flujo.pdf).

| Diagrama | Función |
|---|---|
| [Flujo 1](diagramas/Flujo1_Menu_principal.png) | Menú principal: `main()` |
| [Flujo 2](diagramas/Flujo2_Configurar_opciones.png) | `configurar_opciones()` y validación de datos |
| [Flujo 3](diagramas/Flujo3_Generar_contrasena.png) | `generar_contrasena()` |
| [Flujo 4](diagramas/Flujo4_Evaluar_fortaleza.png) | `evaluar_fortaleza()` |
| [Flujo 5](diagramas/Flujo5_Generar_frase.png) | `generar_frase()` |

## 6. Funcionalidades

| Opción | Caso de uso | Qué hace |
|---|---|---|
| 1 | Configurar opciones | Cambia la longitud y los tipos de caracteres. |
| 2 | Generar una contraseña | Crea una contraseña con al menos un carácter de cada tipo elegido y muestra su fortaleza. |
| 3 | Generar varias | Crea de 1 a 10 contraseñas para elegir una. |
| 4 | Generar una frase | Une de 5 a 10 palabras al azar y un número. Es más fácil de recordar. |
| 5 | Evaluar fortaleza | Clasifica una contraseña y da recomendaciones para mejorarla. |
| 6 | Ver historial | Muestra lo generado en la sesión. |
| 7 | Ver consejos | Muestra siete buenas prácticas de seguridad. |
| 8 | Salir | Borra el historial y termina el programa. |

## 7. Cómo ejecutar el programa

1. Instala [Python 3](https://www.python.org/downloads/).
2. Descarga este repositorio con el botón **Code → Download ZIP** y descomprímelo.
3. Abre una terminal en la carpeta y escribe:

```
python generador_contrasenas.py
```

Ejemplo de la opción 2:

```
========================================================
                   CONTRASEÑA SEGURA
========================================================
Longitud: 12 | Tipos: mayusculas, minusculas, numeros

Contraseña: 58MbJoLsdkNf
Fortaleza:  [##############------] FUERTE (71 bits)
```

## 8. Explicación del sistema

El código está en un solo archivo, [`generador_contrasenas.py`](generador_contrasenas.py), ordenado en tres capas.

**Capa de datos.** Guarda los tipos de caracteres en una tupla, la configuración en un diccionario y el historial en una lista. Todo vive en la memoria. La documentación de Python advierte que las contraseñas no se deben almacenar en un formato recuperable (Python Software Foundation, s.f.-a); por eso el programa no crea archivos.

**Capa de lógica.** Contiene las funciones principales:

- `generar_contrasena()` toma primero un carácter de cada tipo elegido, completa el resto al azar y mezcla todo. Las letras y los números vienen del módulo `string` (Python Software Foundation, s.f.-b). El azar viene del módulo `secrets`, porque `random` no está pensado para seguridad (Python Software Foundation, s.f.-a).
- `evaluar_fortaleza()` calcula la **entropía**, que mide en bits qué tan difícil es adivinar una contraseña:

  > entropía = longitud × log2(caracteres posibles)

  Las palabras comunes, los años y las secuencias casi no suman. Por eso «contraseña123» obtiene solo 16 bits aunque tenga 13 caracteres.
- `validar_entrada()` y `validar_si_no()` repiten la pregunta hasta recibir un dato correcto.

| Nivel | Condición |
|---|---|
| Débil | Menos de 45 bits |
| Media | De 45 a menos de 70 bits, o le falta longitud o variedad |
| Fuerte | 70 bits o más, con 12 caracteres y 3 tipos, o con 16 caracteres o más |

Los límites de 45 y 70 bits son una decisión de este proyecto. El mínimo de 12 caracteres coincide con la recomendación de Google (s.f.). Las frases se clasifican solo por sus bits, que dependen de la cantidad de palabras y no de la cantidad de letras.

**Capa de presentación.** Es el menú. Un bucle `while` lo repite hasta que el usuario elige Salir.

**Cambio respecto al diseño inicial:** el ejemplo del Autónomo 1 usaba frases de 3 palabras. Al calcular la entropía, 3 palabras daban unos 30 bits, un nivel débil. Por eso el mínimo final es de 5 palabras.

**Limitación:** el resultado es una estimación. El programa reconoce una lista corta de palabras comunes, así que una clave con nombres propios puede parecer más fuerte de lo que es.

## 9. Relación con los contenidos de la asignatura

| Unidad | Contenido | Dónde se aplica |
|---|---|---|
| 1 | Análisis de problemas y entorno | Seis pasos, Ishikawa, Python, VS Code y GitHub |
| 2 | Variables, tipos de datos, operadores | Constantes de límites, `int`, `str`, `bool`, `float` y cálculo de la entropía |
| 2 | Algoritmos y diagramas de flujo | Cinco diagramas en la carpeta `diagramas` |
| 3 | Condicionales | `if`, `elif` y `else` en `clasificar()` y `main()`; `and`, `or` y `not` en las validaciones |
| 3 | Bucles | `while` en el menú, `for` al recorrer los caracteres, `break` y `continue` |
| 4 | Tuplas | `CONJUNTOS`, `PARTES_COMUNES` y `CONSEJOS` |
| 4 | Listas | `historial`, `PALABRAS` y `caracteres` |
| 4 | Diccionarios | `configuracion` y cada registro del historial |
| 4 | Funciones | Una función `def` para cada tarea, con parámetros y `return` |

## 10. Pruebas realizadas

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| Letras, decimales o vacío en el menú | Mensaje de error y nueva pregunta | Correcto |
| Longitud 7 y longitud 65 | Error: fuera de rango | Correcto |
| Responder «n» a todos los tipos | Error: elige al menos un tipo | Correcto |
| Contraseñas de 8 a 64 caracteres con todas las combinaciones de tipos | Longitud exacta y al menos un carácter de cada tipo | Correcto |
| Evaluar «123456» | Débil | Débil (3 bits) |
| Evaluar «contraseña123» | Débil | Débil (16 bits) |
| Evaluar «Tr3n-verde!» | Media | Media (69 bits) |
| Evaluar «X7#kLp9$wQz2» | Fuerte | Fuerte (75 bits) |
| Cerrar con Ctrl + C | Termina sin mostrar un error | Correcto |

## 11. Reflexión sobre el impacto de la tecnología

Las nuevas tecnologías cambiaron la forma en que trabajamos, estudiamos y manejamos nuestro dinero. Ese avance trae beneficios, pero también un riesgo: si alguien descubre una contraseña, puede entrar a la vida digital de una persona.

Con este proyecto entendí que la seguridad no depende solo de la tecnología, sino también de las decisiones de las personas. Un programa puede crear una clave muy fuerte, pero no sirve de mucho si el usuario la repite en todas sus cuentas o la comparte. Por eso el sistema no solo genera contraseñas: también explica por qué una es débil y da consejos.

El impacto social que busco es que cualquier persona, sin conocimientos técnicos, pueda protegerse mejor y sin costo. El INCIBE (s.f.) recomienda no reutilizar contraseñas, usar un gestor y activar la verificación en dos pasos, y el programa refuerza esos hábitos.

A futuro, el proyecto podría tener una interfaz gráfica, más palabras para las frases y una consulta segura de contraseñas filtradas. También creo que las contraseñas se combinarán cada vez más con otros métodos, como la huella o el rostro. Aun así, la responsabilidad de cuidar nuestros datos seguirá siendo humana.

## 12. Referencias

Google. (s.f.). *Crear una contraseña segura y proteger mejor la cuenta*. Ayuda de Cuenta de Google. https://support.google.com/accounts/answer/32040?hl=es

INCIBE. (s.f.). *Gestión de contraseñas seguras*. Instituto Nacional de Ciberseguridad. https://www.incibe.es/ciudadania/tematicas/contrasenas-seguras

INCIBE. (2019). *Típicos errores que cometemos al usar nuestras contraseñas, y cómo corregirlos*. Instituto Nacional de Ciberseguridad. https://www.incibe.es/ciudadania/blog/tipicos-errores-que-cometemos-al-usar-nuestras-contrasenas-y-como

Montes, J. (2025, 20 de noviembre). *En serio, ¿no somos capaces de crear mejores contraseñas?* MuyComputer. https://www.muycomputer.com/2025/11/20/en-serio-no-somos-capaces-de-crear-mejores-contrasenas/

Python Software Foundation. (s.f.-a). *secrets: Genera números aleatorios seguros para trabajar con secretos*. Documentación de Python. https://docs.python.org/es/3/library/secrets.html

Python Software Foundation. (s.f.-b). *string: Operaciones comunes de cadenas*. Documentación de Python. https://docs.python.org/es/3/library/string.html

Salazar Tapia, M. P. (2026). *Lógica de Programación: material de clase de las unidades 1 a 4* [Diapositivas]. Universidad Internacional del Ecuador.
