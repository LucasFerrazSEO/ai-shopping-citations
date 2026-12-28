**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# ai-shopping-citations

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![validate](https://github.com/LucasFerrazSEO/ai-shopping-citations/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/ai-shopping-citations/actions/workflows/validate.yml)

`ai-shopping-citations` is an open dataset of the websites that ChatGPT, Gemini and Perplexity cite when someone asks which product is the best for a purpose. The first edition has 8 shopping questions in Brazilian Portuguese, asked 3 times to each assistant on 2026-12-28, with 72 answers and 301 citations of 150 domains.

Created and maintained by Lucas Ferraz, SEO and Generative Engine Optimization specialist in Brazil, under the CC BY 4.0 license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

## At a glance

| | |
|---|---|
| Who it is for | People who work with SEO, Generative Engine Optimization, e-commerce and affiliate content |
| Files | Answers, citations, domains and summary in CSV, inside [data/](data/) |
| Market | Brazil, questions in Portuguese |
| Channel | API with web search, not the app or the website |
| Limitation | Small sample: a snapshot of 8 questions on one day |

## What the first edition shows

<!-- BEGIN:surfaces -->
| Surface | Valid answers | Answers with a cited source | Domains cited per answer (average) | Distinct domains |
|---|---|---|---|---|
| ChatGPT | 24 | 24 | 2.2 | 32 |
| Gemini | 24 | 24 | 8.0 | 96 |
| Perplexity | 24 | 23 | 2.4 | 38 |
| All | 72 | 71 | 4.2 | 150 |
<!-- END:surfaces -->

The assistants cite different kinds of site. In this sample, 60% of ChatGPT citations were product brand sites. Gemini cited more domains per answer, YouTube among them for all 8 questions. In Perplexity, one third of the citations went to news outlets and established review sites.

### Citations by type of domain

<!-- BEGIN:types -->
| Type of domain | ChatGPT | Gemini | Perplexity | All |
|---|---|---|---|---|
| Store, marketplace or price comparison | 4 (8%) | 30 (16%) | 2 (4%) | 36 (12%) |
| Product brand | 32 (60%) | 12 (6%) | 3 (5%) | 47 (16%) |
| News outlet or established review site | 2 (4%) | 37 (19%) | 19 (33%) | 58 (19%) |
| Video platform | 0 (0%) | 21 (11%) | 0 (0%) | 21 (7%) |
| Forum | 0 (0%) | 2 (1%) | 0 (0%) | 2 (1%) |
| Health body, science or government | 12 (23%) | 0 (0%) | 15 (26%) | 27 (9%) |
| Not classified | 3 (6%) | 89 (47%) | 18 (32%) | 110 (37%) |
<!-- END:types -->

### Domains cited in 4 answers or more

<!-- BEGIN:domains -->
| Domain | Type | Answers | Questions | Surfaces |
|---|---|---|---|---|
| `youtube.com` | Video platform | 21 | 8 | Gemini |
| `gov.br` | Health body, science or government | 6 | 2 | ChatGPT, Perplexity |
| `flexform.com.br` | Product brand | 6 | 1 | ChatGPT, Gemini |
| `nespresso.com` | Product brand | 6 | 1 | ChatGPT, Gemini, Perplexity |
| `rtings.com` | News outlet or established review site | 6 | 1 | Gemini, Perplexity |
| `estadao.com.br` | News outlet or established review site | 5 | 4 | Gemini, Perplexity |
| `aceletech.com.br` | Not classified | 5 | 2 | Gemini |
| `wsava.org` | Health body, science or government | 5 | 1 | ChatGPT, Perplexity |
| `mercadolivre.com.br` | Store, marketplace or price comparison | 4 | 3 | ChatGPT, Gemini |
| `techtudo.com.br` | News outlet or established review site | 4 | 3 | Perplexity |
| `promobit.com.br` | Store, marketplace or price comparison | 4 | 2 | Gemini |
| `cafeteiratech.com.br` | Not classified | 4 | 1 | Gemini, Perplexity |
<!-- END:domains -->

"Not classified" gathers mostly small sites that I did not open one by one, so the other types are a floor. A domain counts once per answer.

## Method

- **Questions:** 8, in [data/prompts.json](data/prompts.json).

- What is the best Bluetooth headphone for running? (asked as "Qual o melhor fone de ouvido bluetooth para corrida?")
- What is the best laptop for a university student? (asked as "Qual o melhor notebook para estudante universitário?")
- What is the best air fryer for a family of four? (asked as "Qual a melhor air fryer para família de 4 pessoas?")
- What is the best mattress for back pain? (asked as "Qual o melhor colchão para dor nas costas?")
- What is the best office chair for working from home? (asked as "Qual a melhor cadeira de escritório para home office?")
- What is the best food for a small dog? (asked as "Qual a melhor ração para cachorro de pequeno porte?")
- What is the best sunscreen for oily skin? (asked as "Qual o melhor protetor solar para pele oleosa?")
- What is the best coffee maker for a small apartment? (asked as "Qual a melhor cafeteira para apartamento pequeno?")

- **Runs:** 3 per question and assistant, each in a new conversation, after an instruction to ignore memory and personalization.
- **Models:** `gpt-6-luna`, `gemini-3.8-flash` and `perplexity/sonar`, with web search on and Brazil as the country in ChatGPT and Perplexity.
- **Search reminder:** all 24 first attempts with Gemini came back without a source, so the question was sent again with "search the web before answering". The column `search_reminder` marks it.
- **Citation:** link attached to the text of the answer. Pages that the assistant only consulted are not counted. Each API reports sources in its own way, so the number of citations per answer is not a fair race between assistants.
- **Not measured in this edition:** Claude, Google AI Mode and AI Overviews.

## What you cannot conclude

The data does not show why a site was cited, how much traffic it got or what other countries and languages would show. Answers from the API can differ from the app. Being cited is also different from having the product recommended.

## Rebuild the tables

```bash
python scripts/build.py
```

## Related repositories

Other open source repositories by the same author:

- [affiliate-link-audit](https://github.com/LucasFerrazSEO/affiliate-link-audit): Audits the affiliate links of a page or site: rel, ID, disclosure and broken links.
- [affiliate-programs](https://github.com/LucasFerrazSEO/affiliate-programs): Affiliate programs in Brazil, the US, Europe and Asia, read in official pages.
- [product-review-lint](https://github.com/LucasFerrazSEO/product-review-lint): Checks whether a product review shows evidence of real use.
- [affiliate-schema-templates](https://github.com/LucasFerrazSEO/affiliate-schema-templates): JSON-LD templates and validator for reviews, comparisons and product lists.
- [content-decay-finder](https://github.com/LucasFerrazSEO/content-decay-finder): Finds the pages that lose Google clicks and splits the loss by cause.
- [ai-recommendation-benchmark-brazil](https://github.com/LucasFerrazSEO/ai-recommendation-benchmark-brazil): Open dataset on the companies that AI assistants recommend in Brazil.

## Contributing

Corrections and suggestions are welcome through [GitHub Issues](https://github.com/LucasFerrazSEO/ai-shopping-citations/issues).

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

Data and texts under CC BY 4.0 ([LICENSE](LICENSE)); code under MIT ([LICENSE-CODE](LICENSE-CODE)).
