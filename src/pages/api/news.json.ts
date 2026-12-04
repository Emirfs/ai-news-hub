import { getCollection } from 'astro:content';
import type { APIRoute } from 'astro';
import { getPath } from '../../utils/url';

export const GET: APIRoute = async () => {
  const allNews = (await getCollection('news'))
    .filter((item) => item.data.sourcePolicy === 'primary')
    .sort((a, b) => b.data.pubDate.getTime() - a.data.pubDate.getTime());

  const articles = allNews.map((item) => {
    const slug = item.id.replace(/\.md$/, '');
    const compactTranslations: Record<string, { title: string; description: string; keyTakeaways: string[] }> = {};
    if (item.data.translations) {
      for (const [lang, value] of Object.entries(item.data.translations)) {
        compactTranslations[lang] = {
          title: value.title,
          description: value.description,
          keyTakeaways: value.keyTakeaways || [],
        };
      }
    }

    return {
      id: slug,
      title: item.data.title,
      description: item.data.description,
      pubDate: item.data.pubDate.toISOString(),
      category: item.data.category,
      tags: item.data.tags || [],
      sourceName: item.data.sourceName || '',
      sourceUrl: item.data.sourceUrl || '',
      isWeeklyDigest: Boolean(item.data.isWeeklyDigest),
      keyTakeaways: item.data.keyTakeaways || [],
      url: getPath(`/news/${slug}/`),
      translations: compactTranslations,
    };
  });

  return new Response(
    JSON.stringify({
      generatedAt: new Date().toISOString(),
      notice: 'Source-attributed AI news; claims are not independently verified.',
      count: articles.length,
      articles,
    }),
    {
      headers: {
        'Content-Type': 'application/json; charset=utf-8',
      },
    }
  );
};
