import { Card } from "@/components/common/Card";
import { MetricCard } from "@/components/charts/MetricCard";
import { TrendChart } from "@/components/charts/TrendChart";
import { customerSegments, loyaltyMetrics, offerRecommendations, sentimentTrend } from "@/lib/mock-data";

export default function CustomersPage() {
  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-emerald-300">Customer Intelligence Center</p>
        <h1 className="mt-2 text-3xl font-semibold text-slate-50">Segments, sentiment, loyalty, and personalized offers</h1>
      </div>
      <div className="grid gap-4 md:grid-cols-3">
        {loyaltyMetrics.map((metric) => (
          <MetricCard key={metric.title} {...metric} />
        ))}
      </div>
      <div className="grid gap-6 xl:grid-cols-[1fr_1fr]">
        <Card>
          <h2 className="text-lg font-semibold text-slate-50">Customer segments</h2>
          <div className="mt-4 grid gap-4 md:grid-cols-2">
            {customerSegments.map((segment) => (
              <div key={segment.name} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
                <p className="font-medium text-slate-100">{segment.name}</p>
                <p className="mt-2 text-sm text-slate-400">{segment.customers} customers • growth {segment.growth}</p>
                <p className="mt-2 text-sm text-slate-300">Sentiment {segment.sentiment}</p>
                <p className="mt-1 text-sm text-emerald-300">Loyalty {segment.loyalty}</p>
              </div>
            ))}
          </div>
        </Card>
        <TrendChart
          title="Sentiment analysis"
          description="Rolling sentiment score from support and feedback loops."
          data={sentimentTrend}
          color="#38bdf8"
        />
      </div>
      <Card>
        <h2 className="text-lg font-semibold text-slate-50">Personalized offer recommendations</h2>
        <div className="mt-4 grid gap-4 md:grid-cols-3">
          {offerRecommendations.map((offer) => (
            <div key={offer.segment} className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
              <p className="text-xs uppercase tracking-[0.16em] text-slate-500">{offer.segment}</p>
              <p className="mt-2 font-medium text-slate-100">{offer.offer}</p>
              <p className="mt-3 text-sm text-emerald-300">Expected lift {offer.expectedLift}</p>
            </div>
          ))}
        </div>
      </Card>
    </div>
  );
}
