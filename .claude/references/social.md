# Publication format and writing rules

Used by `/tutorial:draft` (writes the files) and `/tutorial:publish` (publishes them unchanged).

## Files

Everything lives in `<tutorial>/publication/`:

| File | Content |
|---|---|
| `publication.json` | Slug, date and image description |
| `linkedin.md` | The LinkedIn post, exactly as it will appear |
| `x.md` | One tweet, or a thread with tweets separated by a line containing only `---` |
| `article.md` | The blog article, with its Hugo front matter |
| `image.png` | Optional image for both posts |

These files are published as they are. Put no notes, titles or comments in them.

### `publication.json`

```json
{
  "slug": "rag-from-scratch",
  "schedule_at": "2027-01-05T08:45:00+01:00",
  "image_alt": "Bar chart of hit@1 for six retrieval setups"
}
```

- `slug`: lowercase kebab-case. It becomes the article's file name and URL.
- `schedule_at`: ISO 8601 with the UTC offset of Europe/Paris on that day (`+01:00` in winter, `+02:00` in summer). Default: the next Tuesday or Thursday at 08:45, at least two days away so there is time to review.
- `image_alt`: required if `image.png` exists. Omit it otherwise.

## Checker

```bash
python .claude/scripts/check-publication.py <tutorial>/publication
```

It checks the files, the JSON, the article's front matter and images, and the length of each text. X counts a URL as 23 characters and an emoji as 2; the script does the same. It exits with 1 if there is an error.

## Writing rules for all texts

- Write in English, in the first person singular, for data scientists and ML engineers.
- Every number and claim comes from the tutorial. Give the scale of the test with the result (model, hardware, number of questions).
- Include one limit or one surprise. It is often the most useful part.
- Short sentences, plain words. No hype ("game changer", "revolutionary"), no "In today's world", no fake suspense.
- Write links in full, starting with `https://`.
- Link the posts to the tutorial on GitHub, not to the blog article: the article may not be online yet when the posts go out.

## LinkedIn

- 800 to 1,500 characters. The limit is 3,000.
- The first two lines show before "see more": put the main result there.
- Plain text only. LinkedIn does not render Markdown, so no `**`, `#` or `[text](url)`.
- Short paragraphs, then the link, then at most 3 hashtags.

## X

- 1 to 5 tweets, each at most 280 characters. Aim for 250.
- The first tweet must make sense alone and give the main result.
- The link goes in the last tweet. At most one hashtag in the thread.
- Plain text only, no Markdown.

## Article

Front matter, as on the blog:

```yaml
---
title: "Build and Measure a RAG System from Scratch"
date: 2027-01-05
draft: false
tags: ["rag", "retrieval", "llm"]
toc: true
summary: "One or two sentences with the main result."
---
```

- `date`: the day you write the draft. Hugo does not build pages dated in the future.
- Open with the problem and the result, then numbered `##` sections, and finish with key takeaways and a link to the notebook.
- Do not paste the README. Explain the reasoning, with short code extracts taken from the tutorial.
- Images are PNG files, referenced by a path relative to `publication/` (`![alt](chart.png)` or `![alt](../assets/chart.png)`).
- Links to files of the tutorial are full GitHub URLs. Relative links break on the blog.

## Image

Use a chart or diagram from the tutorial if there is one. Otherwise go without: do not generate an image that shows results the tutorial does not contain.
