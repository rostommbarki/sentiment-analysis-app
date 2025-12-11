import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../../environments/environment';
import { NewsArticle } from '../models/sentiment.model';

@Injectable({
  providedIn: 'root'
})
export class NewsService {
  private apiUrl = `${environment.apiUrl}/news`;

  constructor(private http: HttpClient) {}

  getFinancialNews(
    query: string = 'stock market finance trading',
    language: string = 'en',
    limit: number = 20
  ): Observable<NewsArticle[]> {
    const params = new HttpParams()
      .set('query', query)
      .set('language', language)
      .set('limit', limit.toString());
    
    return this.http.get<NewsArticle[]>(`${this.apiUrl}/financial`, { params });
  }

  getTopHeadlines(
    category: string = 'business',
    country: string = 'us',
    limit: number = 20
  ): Observable<NewsArticle[]> {
    const params = new HttpParams()
      .set('category', category)
      .set('country', country)
      .set('limit', limit.toString());
    
    return this.http.get<NewsArticle[]>(`${this.apiUrl}/headlines`, { params });
  }

  getNewsBySymbol(symbol: string, limit: number = 10): Observable<NewsArticle[]> {
    const params = new HttpParams().set('limit', limit.toString());
    return this.http.get<NewsArticle[]>(`${this.apiUrl}/symbol/${symbol}`, { params });
  }
}
