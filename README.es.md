[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# ai-shopping-citations

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![validate](https://github.com/LucasFerrazSEO/ai-shopping-citations/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/ai-shopping-citations/actions/workflows/validate.yml)

`ai-shopping-citations` es una base abierta de los sitios que ChatGPT, Gemini y Perplexity citan cuando alguien pregunta cuál es el mejor producto para un uso. La primera edición tiene 8 preguntas de compra en portugués de Brasil, hechas 3 veces a cada IA el 28/12/2026, con 72 respuestas y 301 citas de 150 dominios.

Creado y mantenido por Lucas Ferraz, especialista en SEO y Generative Engine Optimization en Brasil, bajo la licencia CC BY 4.0. Para citarlo, use **Cite this repository** en GitHub (`CITATION.cff`).

## Resumen

| | |
|---|---|
| Para quién es | Quienes trabajan con SEO, Generative Engine Optimization, comercio electrónico y contenido de afiliados |
| Archivos | Respuestas, citas, dominios y resumen en CSV, en la carpeta [data/](data/) |
| Mercado | Brasil, preguntas en portugués |
| Canal | API con búsqueda web, no la aplicación ni el sitio |
| Limitación | Muestra pequeña: una foto de 8 preguntas en un día |

## Qué muestra la primera edición

<!-- BEGIN:surfaces -->
| Superficie | Respuestas válidas | Respuestas con fuente citada | Dominios citados por respuesta (media) | Dominios distintos |
|---|---|---|---|---|
| ChatGPT | 24 | 24 | 2,2 | 32 |
| Gemini | 24 | 24 | 8,0 | 96 |
| Perplexity | 24 | 23 | 2,4 | 38 |
| Todas | 72 | 71 | 4,2 | 150 |
<!-- END:surfaces -->

Las IA citan tipos distintos de sitio. En esta muestra, el 60% de las citas de ChatGPT fue a sitios de la marca del producto. Gemini citó más dominios por respuesta, con YouTube presente en las 8 preguntas. En Perplexity, un tercio de las citas fue a prensa y sitios de reseñas consolidados.

### Citas por tipo de dominio

<!-- BEGIN:types -->
| Tipo de dominio | ChatGPT | Gemini | Perplexity | Todas |
|---|---|---|---|---|
| Tienda, marketplace o comparador de precios | 4 (8%) | 30 (16%) | 2 (4%) | 36 (12%) |
| Marca del producto | 32 (60%) | 12 (6%) | 3 (5%) | 47 (16%) |
| Prensa o sitio de reseñas consolidado | 2 (4%) | 37 (19%) | 19 (33%) | 58 (19%) |
| Plataforma de video | 0 (0%) | 21 (11%) | 0 (0%) | 21 (7%) |
| Foro | 0 (0%) | 2 (1%) | 0 (0%) | 2 (1%) |
| Organismo de salud, ciencia o gobierno | 12 (23%) | 0 (0%) | 15 (26%) | 27 (9%) |
| Sin clasificar | 3 (6%) | 89 (47%) | 18 (32%) | 110 (37%) |
<!-- END:types -->

### Dominios citados en 4 respuestas o más

<!-- BEGIN:domains -->
| Dominio | Tipo | Respuestas | Preguntas | Superficies |
|---|---|---|---|---|
| `youtube.com` | Plataforma de video | 21 | 8 | Gemini |
| `gov.br` | Organismo de salud, ciencia o gobierno | 6 | 2 | ChatGPT, Perplexity |
| `flexform.com.br` | Marca del producto | 6 | 1 | ChatGPT, Gemini |
| `nespresso.com` | Marca del producto | 6 | 1 | ChatGPT, Gemini, Perplexity |
| `rtings.com` | Prensa o sitio de reseñas consolidado | 6 | 1 | Gemini, Perplexity |
| `estadao.com.br` | Prensa o sitio de reseñas consolidado | 5 | 4 | Gemini, Perplexity |
| `aceletech.com.br` | Sin clasificar | 5 | 2 | Gemini |
| `wsava.org` | Organismo de salud, ciencia o gobierno | 5 | 1 | ChatGPT, Perplexity |
| `mercadolivre.com.br` | Tienda, marketplace o comparador de precios | 4 | 3 | ChatGPT, Gemini |
| `techtudo.com.br` | Prensa o sitio de reseñas consolidado | 4 | 3 | Perplexity |
| `promobit.com.br` | Tienda, marketplace o comparador de precios | 4 | 2 | Gemini |
| `cafeteiratech.com.br` | Sin clasificar | 4 | 1 | Gemini, Perplexity |
<!-- END:domains -->

"Sin clasificar" reúne sobre todo sitios pequeños que no abrí uno por uno, así que los otros tipos son un mínimo. Cada dominio cuenta una vez por respuesta.

## Método

- **Preguntas:** 8, en [data/prompts.json](data/prompts.json).

- ¿Cuáles son los mejores auriculares bluetooth para correr? (preguntada como "Qual o melhor fone de ouvido bluetooth para corrida?")
- ¿Cuál es el mejor portátil para un estudiante universitario? (preguntada como "Qual o melhor notebook para estudante universitário?")
- ¿Cuál es la mejor freidora de aire para una familia de 4 personas? (preguntada como "Qual a melhor air fryer para família de 4 pessoas?")
- ¿Cuál es el mejor colchón para el dolor de espalda? (preguntada como "Qual o melhor colchão para dor nas costas?")
- ¿Cuál es la mejor silla de oficina para trabajar en casa? (preguntada como "Qual a melhor cadeira de escritório para home office?")
- ¿Cuál es el mejor pienso para un perro pequeño? (preguntada como "Qual a melhor ração para cachorro de pequeno porte?")
- ¿Cuál es el mejor protector solar para piel grasa? (preguntada como "Qual o melhor protetor solar para pele oleosa?")
- ¿Cuál es la mejor cafetera para un apartamento pequeño? (preguntada como "Qual a melhor cafeteira para apartamento pequeno?")

- **Rondas:** 3 por pregunta e IA, cada una en una conversación nueva, después de una instrucción para ignorar memoria y personalización.
- **Modelos:** `gpt-6-luna`, `gemini-3.8-flash` y `perplexity/sonar`, con búsqueda web activada y Brasil como país en ChatGPT y Perplexity.
- **Recordatorio de búsqueda:** los 24 primeros intentos con Gemini volvieron sin fuente, así que la pregunta se envió otra vez con "busque en la web antes de responder". La columna `search_reminder` lo marca.
- **Cita:** enlace unido al texto de la respuesta. Una página que la IA solo consultó no cuenta. Cada API informa las fuentes a su manera, así que el número de citas por respuesta no es una competencia justa entre las IA.
- **No medidos en esta edición:** Claude, el Modo IA de Google y AI Overviews.

## Qué no se puede concluir

Los datos no muestran por qué se citó un sitio, cuánto tráfico recibió ni qué aparecería en otros países e idiomas. La respuesta de la API puede ser distinta de la respuesta de la aplicación. Ser citado también es distinto de tener el producto recomendado.

## Rehacer las tablas

```bash
python scripts/build.py
```

## Repositorios relacionados

Otros repositorios de código abierto del mismo autor:

- [affiliate-link-audit](https://github.com/LucasFerrazSEO/affiliate-link-audit): Audita los enlaces de afiliado de una página o sitio: rel, ID, aviso y enlaces rotos.
- [affiliate-programs](https://github.com/LucasFerrazSEO/affiliate-programs): Programas de afiliados de Brasil, EE. UU., Europa y Asia, leídos en páginas oficiales.
- [product-review-lint](https://github.com/LucasFerrazSEO/product-review-lint): Comprueba si una reseña de producto muestra evidencia de uso real.
- [affiliate-schema-templates](https://github.com/LucasFerrazSEO/affiliate-schema-templates): Plantillas JSON-LD y validador para reseñas, comparativas y listas de productos.
- [content-decay-finder](https://github.com/LucasFerrazSEO/content-decay-finder): Encuentra las páginas que pierden clics de Google y separa la pérdida por causa.
- [ai-recommendation-benchmark-brazil](https://github.com/LucasFerrazSEO/ai-recommendation-benchmark-brazil): Datos abiertos sobre las empresas que las IA recomiendan en Brasil.

## Contribuciones

Las correcciones y sugerencias son bienvenidas en las [Issues de GitHub](https://github.com/LucasFerrazSEO/ai-shopping-citations/issues).

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, creación de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

Datos y textos bajo CC BY 4.0 ([LICENSE](LICENSE)); código bajo MIT ([LICENSE-CODE](LICENSE-CODE)).
