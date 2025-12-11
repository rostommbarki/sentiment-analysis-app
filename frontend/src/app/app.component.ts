import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterOutlet } from '@angular/router';
import { MatToolbarModule } from '@angular/material/toolbar';
import { MatIconModule } from '@angular/material/icon';
import { MatButtonModule } from '@angular/material/button';
import { MarketSummaryComponent } from './components/market-summary/market-summary.component';
import { NewsSentimentComponent } from './components/news-sentiment/news-sentiment.component';
import { SentimentChartComponent } from './components/sentiment-chart/sentiment-chart.component';
import { TrendsComponent } from './components/trends/trends.component';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [
    CommonModule,
    RouterOutlet,
    MatToolbarModule,
    MatIconModule,
    MatButtonModule,
    MarketSummaryComponent,
    NewsSentimentComponent,
    SentimentChartComponent,
    TrendsComponent
  ],
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.scss']
})
export class AppComponent {
  title = 'Market Sentiment Analyzer';
}
