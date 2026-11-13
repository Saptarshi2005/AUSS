import chaptersData from './handbookChapters.json';

export interface HandbookChapter {
  id: string;
  title: string;
  summary: string;
  content: string;
}

export const HANDBOOK_CHAPTERS: HandbookChapter[] = chaptersData as HandbookChapter[];
