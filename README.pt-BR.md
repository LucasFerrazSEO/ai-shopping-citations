[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# ai-shopping-citations

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![validate](https://github.com/LucasFerrazSEO/ai-shopping-citations/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/ai-shopping-citations/actions/workflows/validate.yml)

`ai-shopping-citations` é uma base aberta dos sites que ChatGPT, Gemini e Perplexity citam quando alguém pergunta qual é o melhor produto para um uso. A primeira edição tem 8 perguntas de compra em português do Brasil, feitas 3 vezes a cada IA em 28/12/2026, com 72 respostas e 301 citações de 150 domínios.

Criado e mantido por Lucas Ferraz, especialista em SEO e Generative Engine Optimization no Brasil, sob a licença CC BY 4.0. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

## Resumo

| | |
|---|---|
| Para quem é | Quem trabalha com SEO, Generative Engine Optimization, e-commerce e conteúdo de afiliado |
| Arquivos | Respostas, citações, domínios e resumo em CSV, na pasta [data/](data/) |
| Mercado | Brasil, perguntas em português |
| Canal | API com busca na web, não o aplicativo nem o site |
| Limitação | Amostra pequena: retrato de 8 perguntas em um dia |

## O que a primeira edição mostra

<!-- BEGIN:surfaces -->
| Superfície | Respostas válidas | Respostas com fonte citada | Domínios citados por resposta (média) | Domínios diferentes |
|---|---|---|---|---|
| ChatGPT | 24 | 24 | 2,2 | 32 |
| Gemini | 24 | 24 | 8,0 | 96 |
| Perplexity | 24 | 23 | 2,4 | 38 |
| Todas | 72 | 71 | 4,2 | 150 |
<!-- END:surfaces -->

As IAs citam tipos diferentes de site. Nesta amostra, 60% das citações do ChatGPT foram de sites da marca do produto. O Gemini citou mais domínios por resposta, com o YouTube presente nas 8 perguntas. No Perplexity, um terço das citações foi para imprensa e sites de reviews estabelecidos.

### Citações por tipo de domínio

<!-- BEGIN:types -->
| Tipo de domínio | ChatGPT | Gemini | Perplexity | Todas |
|---|---|---|---|---|
| Loja, marketplace ou comparador de preço | 4 (8%) | 30 (16%) | 2 (4%) | 36 (12%) |
| Marca do produto | 32 (60%) | 12 (6%) | 3 (5%) | 47 (16%) |
| Imprensa ou site de reviews estabelecido | 2 (4%) | 37 (19%) | 19 (33%) | 58 (19%) |
| Plataforma de vídeo | 0 (0%) | 21 (11%) | 0 (0%) | 21 (7%) |
| Fórum | 0 (0%) | 2 (1%) | 0 (0%) | 2 (1%) |
| Órgão de saúde, ciência ou governo | 12 (23%) | 0 (0%) | 15 (26%) | 27 (9%) |
| Não classificado | 3 (6%) | 89 (47%) | 18 (32%) | 110 (37%) |
<!-- END:types -->

### Domínios citados em 4 respostas ou mais

<!-- BEGIN:domains -->
| Domínio | Tipo | Respostas | Perguntas | Superfícies |
|---|---|---|---|---|
| `youtube.com` | Plataforma de vídeo | 21 | 8 | Gemini |
| `gov.br` | Órgão de saúde, ciência ou governo | 6 | 2 | ChatGPT, Perplexity |
| `flexform.com.br` | Marca do produto | 6 | 1 | ChatGPT, Gemini |
| `nespresso.com` | Marca do produto | 6 | 1 | ChatGPT, Gemini, Perplexity |
| `rtings.com` | Imprensa ou site de reviews estabelecido | 6 | 1 | Gemini, Perplexity |
| `estadao.com.br` | Imprensa ou site de reviews estabelecido | 5 | 4 | Gemini, Perplexity |
| `aceletech.com.br` | Não classificado | 5 | 2 | Gemini |
| `wsava.org` | Órgão de saúde, ciência ou governo | 5 | 1 | ChatGPT, Perplexity |
| `mercadolivre.com.br` | Loja, marketplace ou comparador de preço | 4 | 3 | ChatGPT, Gemini |
| `techtudo.com.br` | Imprensa ou site de reviews estabelecido | 4 | 3 | Perplexity |
| `promobit.com.br` | Loja, marketplace ou comparador de preço | 4 | 2 | Gemini |
| `cafeteiratech.com.br` | Não classificado | 4 | 1 | Gemini, Perplexity |
<!-- END:domains -->

"Não classificado" reúne sobretudo sites pequenos que não abri um a um, então os outros tipos são um piso. Cada domínio conta uma vez por resposta.

## Método

- **Perguntas:** 8, em [data/prompts.json](data/prompts.json).

- Qual o melhor fone de ouvido bluetooth para corrida?
- Qual o melhor notebook para estudante universitário?
- Qual a melhor air fryer para família de 4 pessoas?
- Qual o melhor colchão para dor nas costas?
- Qual a melhor cadeira de escritório para home office?
- Qual a melhor ração para cachorro de pequeno porte?
- Qual o melhor protetor solar para pele oleosa?
- Qual a melhor cafeteira para apartamento pequeno?

- **Rodadas:** 3 por pergunta e IA, cada uma em conversa nova, depois de uma instrução para ignorar memória e personalização.
- **Modelos:** `gpt-6-luna`, `gemini-3.8-flash` e `perplexity/sonar`, com busca na web ligada e Brasil como país no ChatGPT e no Perplexity.
- **Lembrete de busca:** as 24 primeiras tentativas com o Gemini voltaram sem fonte, então a pergunta foi reenviada com "Pesquise na web antes de responder". A coluna `search_reminder` marca isso.
- **Citação:** link ligado ao texto da resposta. Página que a IA só consultou não conta. Cada API informa as fontes do seu jeito, então o número de citações por resposta não é uma disputa justa entre as IAs.
- **Não medidos nesta edição:** Claude, Modo IA do Google e AI Overviews.

## O que não dá para concluir

Os dados não mostram por que um site foi citado, quanto tráfego recebeu nem o que apareceria em outros países e idiomas. A resposta da API pode ser diferente da resposta do aplicativo. Ser citado também é diferente de ter o produto recomendado.

## Refazer as tabelas

```bash
python scripts/build.py
```

## Repositórios relacionados

Outros repositórios de código aberto do mesmo autor:

- [affiliate-link-audit](https://github.com/LucasFerrazSEO/affiliate-link-audit): Audita os links de afiliado de uma página ou site: rel, ID, aviso e link quebrado.
- [affiliate-programs](https://github.com/LucasFerrazSEO/affiliate-programs): Programas de afiliados do Brasil, EUA, Europa e Ásia, lidos em páginas oficiais.
- [product-review-lint](https://github.com/LucasFerrazSEO/product-review-lint): Confere se um review de produto mostra evidência de uso real.
- [affiliate-schema-templates](https://github.com/LucasFerrazSEO/affiliate-schema-templates): Modelos de JSON-LD e validador para reviews, comparativos e listas de produtos.
- [content-decay-finder](https://github.com/LucasFerrazSEO/content-decay-finder): Acha as páginas que perdem cliques do Google e separa a perda por causa.
- [ai-recommendation-benchmark-brazil](https://github.com/LucasFerrazSEO/ai-recommendation-benchmark-brazil): Dados abertos sobre as empresas que as IAs recomendam no Brasil.

## Contribuição

Correções e sugestões são bem-vindas pelas [Issues do GitHub](https://github.com/LucasFerrazSEO/ai-shopping-citations/issues).

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

Dados e textos sob CC BY 4.0 ([LICENSE](LICENSE)); código sob MIT ([LICENSE-CODE](LICENSE-CODE)).
