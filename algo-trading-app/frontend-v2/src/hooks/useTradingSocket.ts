import { useState, useEffect, useCallback } from 'react';

export const useTradingSocket = (url: string) => {
  const [messages, setMessages] = useState<any[]>([]);
  const [marketData, setMarketData] = useState<any>(null);
  const [metrics, setMetrics] = useState<any>(null);
  const [orderBook, setOrderBook] = useState<any>(null);
  const [sentiment, setSentiment] = useState<any>(null);
  const [socket, setSocket] = useState<WebSocket | null>(null);

  useEffect(() => {
    const ws = new WebSocket(url);
    setSocket(ws);

    ws.onmessage = (event) => {
      const { type, data } = JSON.parse(event.data);
      switch (type) {
        case 'MarketEvent': setMarketData(data); break;
        case 'PerformanceMetricsEvent': setMetrics(data); break;
        case 'OrderBookEvent': setOrderBook(data); break;
        case 'SentimentEvent': setSentiment(data); break;
        case 'SignalEvent': 
        case 'OrderEvent':
          setMessages(prev => [data, ...prev].slice(0, 50));
          break;
      }
    };

    return () => ws.close();
  }, [url]);

  const sendAction = useCallback((action: string, payload: any) => {
    if (socket && socket.readyState === WebSocket.OPEN) {
      socket.send(JSON.stringify({ action, ...payload }));
    }
  }, [socket]);

  return { marketData, metrics, orderBook, sentiment, messages, sendAction };
};
