import { getCollection } from 'astro:content';
import type { APIRoute } from 'astro';
import { getPath } from '../utils/url';
import trendingRepos from '../data/trending_repos.json';
import emergingRepos from '../data/emerging_repos.json';

export const GET: APIRoute = async () => {
  const allNews = (await getCollection('news'))
    .filter((item) => item.data.sourcePolicy === 'primary')
    .sort((a, b) => b.data.pubDate.getTime() - a.data.pubDate.getTime());

  const articles = allNews.map((item) => {
    const slug = item.id.replace(/\.md$/, '');
    const localizedTitles: Record<string, string> = {};
    if (item.data.translations) {
      for (const [lang, val] of Object.entries(item.data.translations)) {
        if (val.title) localizedTitles[lang] = val.title;
      }
    }

    return {
      type: 'article',
      id: slug,
      title: item.data.title,
      localizedTitles,
      description: item.data.description,
      category: item.data.category,
      sourceName: item.data.sourceName || '',
      tags: item.data.tags || [],
      date: item.data.pubDate.toISOString(),
      url: getPath(`/news/${slug}/`),
    };
  });

  const repos = [...trendingRepos, ...emergingRepos].map((repo: any) => ({
    type: 'repo',
    id: repo.name,
    title: repo.name,
    localizedTitles: {},
    description: repo.description || '',
    category: repo.tag || 'Open Source',
    sourceName: `GitHub • ★ ${repo.stars}`,
    tags: [repo.language || 'AI'],
    date: repo.pushed_at || '',
    url: repo.url,
  }));

  return new Response(JSON.stringify([...articles, ...repos]), {
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
    },
  });
};
