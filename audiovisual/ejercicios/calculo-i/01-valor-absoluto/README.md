# Cálculo I · Ejercicios resueltos · 01

**Valor absoluto.** Una inecuación por dos métodos y una demostración mediante distancias. Duración de 9 min 57 s. La lectura asociada es [§ 1.2 · Valor absoluto, distancia y desigualdades](https://matematicaabierta.cl/libros/capitulos/cpm-c01-02.html).

- [Desarrollo matemático y plan de animación](NOTAS.md)
- [Cómo reconstruir o modificar el episodio](../../README.md)
- [Archivos para YouTube](publicacion/README.md)
- [Control de la edición aprobada](QA_FINAL.md)

## Cómo se organiza la lección

| Escenas | Contenido | Fuente |
| --- | --- | --- |
| Apertura | Animación oficial y piano de MA | [Adaptación a 24 fps](../../produccion/intro24.py) |
| P01–P02 | Enunciados y dominio del cociente | [Planteamiento](planteamiento.py) |
| P03–P07 | Comparación de cuadrados y factorización | [Primer método](cuadrados.py) |
| P08–P10 | Las dos desigualdades e intersección de los intervalos | [Segundo método](intervalos.py) |
| P11–P13 | Suma de distancias y caso de igualdad | [Demostración](distancias.py) |
| P14 | Recapitulación | [Síntesis](sintesis.py) |

La [ficha](episodio.json) contiene los títulos, rótulos y pausas. La [pizarra](pizarra.py) sincroniza las acciones de Manim con la duración de cada toma. La [locución](guion.json) conserva la pronunciación en español. En los [subtítulos](cortes.txt) se usa notación matemática para facilitar la lectura. La primera frase presenta el ejercicio como una forma de evaluar el dominio del álgebra escolar. El video se centra en los ejercicios y omite el nombre del profesor.

## Qué preservar

La referencia de audio son las [77 tomas sintéticas definitivas](aprobado/tomas.json). Los archivos FLAC contienen la voz que se aprobó, incluidos los ajustes expresivos. El [perfil y la receta de síntesis](../../voz/README.md) permiten experimentar con nuevas lecturas. Las marcas relativas de cada escena se guardan en [marcas](aprobado/marcas) y las posiciones en el video completo en [tiempos.json](aprobado/tiempos.json). La apertura ya está incluida en los tiempos globales.

Para retocar una escena trabaja en una copia de revisión. Si se cambia un signo, comprueba el enunciado, la fórmula animada, el guion hablado y el subtítulo correspondiente. La cota inferior da R + 1 positivo y la superior da R − 1 negativo. La solución de la inecuación es el intervalo abierto desde 3/8 hasta infinito. En el segundo ejercicio, la igualdad se alcanza únicamente en x = 2.
