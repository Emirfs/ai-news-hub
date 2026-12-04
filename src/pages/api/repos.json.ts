import type { APIRoute } from 'astro';
import trendingRepos from '../../data/trending_repos.json';
import emergingRepos from '../../data/emerging_repos.json';

export const GET: APIRoute = async () => {
  return new Response(
    JSON.stringify({
      generatedAt: new Date().toISOString(),
      trending: trendingRepos,
      emerging: emergingRepos,
    }),
    {
      headers: {
        'Content-Type': 'application/json; charset=utf-8',
      },
    }
  );
};
