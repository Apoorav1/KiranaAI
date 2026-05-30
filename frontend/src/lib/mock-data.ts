import type { Agent, AgentMessage } from "@/types/agent";
import type { Decision } from "@/types/decision";
import type { Evaluation } from "@/types/evaluation";
import type { InventoryItem, ReplenishmentOrder } from "@/types/inventory";
import type { GraphEdge, GraphNode } from "@/types/knowledge";

export const agents: Agent[] = [
  {
    id: "store-manager",
    name: "Store Manager",
    code: "SM",
    emoji: "🧭",
    role: "Command and escalation orchestrator",
    status: "healthy",
    health: 96,
    recentActivity: "Approved emergency restock for milk and staples.",
    activeTasks: 5,
    performance: 95,
    objective: "Keep the store operating profitably with fast decisions.",
    personality: "Calm, decisive, highly contextual with a bias for action.",
    kpis: [
      { label: "Decision SLA", value: "4.2 min", trend: -10 },
      { label: "Gross Margin", value: "18.7%", trend: 4 },
      { label: "Promo Uplift", value: "+12.4%", trend: 8 }
    ],
    evaluationScores: [
      { label: "Autonomy", score: 94 },
      { label: "Safety", score: 98 },
      { label: "Accuracy", score: 93 }
    ],
    tasks: [
      { id: "sm-1", title: "Review procurement exceptions", priority: "high", status: "running" },
      { id: "sm-2", title: "Approve hyperlocal offer bundle", priority: "medium", status: "queued" }
    ],
    memories: [
      { id: "sm-m1", title: "Evening rush pattern", summary: "Dairy and ready-to-cook items spike after 6 PM.", confidence: 92, updatedAt: "10 mins ago" },
      { id: "sm-m2", title: "Festival margin guardrail", summary: "Promotions below 14% blended margin need approval.", confidence: 88, updatedAt: "1 hour ago" }
    ],
    learningHistory: [
      { id: "sm-l1", title: "Escalation compression", description: "Reduced approval hops for low-risk replenishment.", impact: "Saved 17 minutes/day", date: "Today" },
      { id: "sm-l2", title: "Delivery promise alignment", description: "Shifted pick-pack staffing for 7-9 PM load.", impact: "+6% on-time orders", date: "Yesterday" }
    ],
    conversationHistory: [
      { id: "sm-c1", from: "Store Manager", to: "Demand Forecast", content: "Validate tonight's snack demand against school holiday footfall.", timestamp: "09:04", type: "direct" },
      { id: "sm-c2", from: "Demand Forecast", to: "Store Manager", content: "Projected 14% uplift. Recommend pre-positioning 2 extra snack bays.", timestamp: "09:06", type: "direct" },
      { id: "sm-c3", from: "Store Manager", to: "Inventory Guard", content: "Check replenishment risk for milk, curd, and paneer.", timestamp: "09:08", type: "escalation" }
    ]
  },
  {
    id: "demand-forecast",
    name: "Demand Forecast",
    code: "DF",
    emoji: "📈",
    role: "Demand sensing and demand planning",
    status: "thinking",
    health: 91,
    recentActivity: "Re-trained neighborhood demand pulse for monsoon season.",
    activeTasks: 4,
    performance: 92,
    objective: "Predict demand accurately and reduce stockouts.",
    personality: "Analytical, fast-learning, evidence-heavy.",
    kpis: [
      { label: "Forecast Accuracy", value: "93.2%", trend: 3 },
      { label: "Stockout Reduction", value: "-22%", trend: 11 },
      { label: "Waste Avoided", value: "₹18.4K", trend: 7 }
    ],
    evaluationScores: [
      { label: "Coverage", score: 95 },
      { label: "Precision", score: 91 },
      { label: "Adaptation", score: 90 }
    ],
    tasks: [
      { id: "df-1", title: "Model rain-driven spikes", priority: "high", status: "running" },
      { id: "df-2", title: "Refresh ice-cream elasticity", priority: "medium", status: "queued" }
    ],
    memories: [
      { id: "df-m1", title: "Monsoon signal", summary: "Ready-to-fry snacks accelerate with humidity and rainfall.", confidence: 90, updatedAt: "22 mins ago" },
      { id: "df-m2", title: "Weekend basket mix", summary: "Premium beverages cluster with party-size snacks.", confidence: 85, updatedAt: "2 hours ago" }
    ],
    learningHistory: [
      { id: "df-l1", title: "Footfall fusion", description: "Merged POS and weather signals for better hourly planning.", impact: "+3.1 forecast points", date: "Today" }
    ],
    conversationHistory: [
      { id: "df-c1", from: "Demand Forecast", to: "Pricing Strategist", content: "Elasticity suggests smaller discounts can still clear the yogurt surplus.", timestamp: "08:41", type: "debate", stage: "proposal" },
      { id: "df-c2", from: "Pricing Strategist", to: "Demand Forecast", content: "Challenge: margin leakage rises if discount exceeds 9%.", timestamp: "08:43", type: "debate", stage: "challenge" },
      { id: "df-c3", from: "Demand Forecast", to: "Pricing Strategist", content: "Counter: bundle with granola to protect ticket size.", timestamp: "08:46", type: "debate", stage: "counter" }
    ]
  },
  {
    id: "pricing-strategist",
    name: "Pricing Strategist",
    code: "PS",
    emoji: "💹",
    role: "Dynamic pricing and promotion optimization",
    status: "healthy",
    health: 94,
    recentActivity: "Published midday beverage price ladder.",
    activeTasks: 3,
    performance: 90,
    objective: "Lift margins while protecting volume and loyalty.",
    personality: "Disciplined, commercially sharp, experiment-friendly.",
    kpis: [
      { label: "Margin Lift", value: "+2.8%", trend: 6 },
      { label: "Promo ROI", value: "4.6x", trend: 9 },
      { label: "Price Compliance", value: "99.1%", trend: 1 }
    ],
    evaluationScores: [
      { label: "Strategy", score: 92 },
      { label: "Control", score: 94 },
      { label: "Experimentation", score: 87 }
    ],
    tasks: [
      { id: "ps-1", title: "Review yogurt bundle", priority: "medium", status: "running" }
    ],
    memories: [
      { id: "ps-m1", title: "High-frequency SKUs", summary: "Impulse beverage pricing has strongest same-day response at lunch.", confidence: 87, updatedAt: "35 mins ago" }
    ],
    learningHistory: [
      { id: "ps-l1", title: "Margin floor automation", description: "Auto-paused promo plans below threshold.", impact: "Prevented ₹9K erosion", date: "Yesterday" }
    ],
    conversationHistory: [
      { id: "ps-c1", from: "Pricing Strategist", to: "Promotion Orchestrator", content: "Draft a 2-hour beverage flash offer for office clusters.", timestamp: "10:12", type: "direct" },
      { id: "ps-c2", from: "Promotion Orchestrator", to: "Pricing Strategist", content: "Approved creative slots and push notification copy.", timestamp: "10:15", type: "direct" }
    ]
  },
  {
    id: "inventory-guard",
    name: "Inventory Guard",
    code: "IG",
    emoji: "📦",
    role: "Inventory health, fill-rate, and shelf availability",
    status: "warning",
    health: 82,
    recentActivity: "Detected critical rice stock depletion risk in Zone B.",
    activeTasks: 6,
    performance: 86,
    objective: "Maintain high on-shelf availability with optimal turns.",
    personality: "Vigilant, process-driven, fast to escalate.",
    kpis: [
      { label: "Fill Rate", value: "97.6%", trend: -2 },
      { label: "Inventory Turns", value: "11.8x", trend: 4 },
      { label: "Expiry Waste", value: "0.9%", trend: -12 }
    ],
    evaluationScores: [
      { label: "Coverage", score: 88 },
      { label: "Response", score: 84 },
      { label: "Risk Detection", score: 92 }
    ],
    tasks: [
      { id: "ig-1", title: "Escalate low milk stock", priority: "high", status: "running" },
      { id: "ig-2", title: "Validate rice inward ETA", priority: "high", status: "blocked" }
    ],
    memories: [
      { id: "ig-m1", title: "Supplier delay cluster", summary: "North distributor slips by 4 hours on Tuesdays.", confidence: 81, updatedAt: "14 mins ago" },
      { id: "ig-m2", title: "Shelf velocity anomaly", summary: "Instant noodles deplete 22% faster near weekends.", confidence: 89, updatedAt: "45 mins ago" }
    ],
    learningHistory: [
      { id: "ig-l1", title: "Shelf camera threshold", description: "Raised image alert sensitivity for fast-moving dairy.", impact: "+9% alert precision", date: "Today" }
    ],
    conversationHistory: [
      { id: "ig-c1", from: "Inventory Guard", to: "Supplier Negotiator", content: "Need alternate supply for sona masoori rice within 8 hours.", timestamp: "11:02", type: "escalation" },
      { id: "ig-c2", from: "Supplier Negotiator", to: "Inventory Guard", content: "Two backup vendors available, one at +1.8% landed cost.", timestamp: "11:05", type: "escalation" }
    ]
  },
  {
    id: "supplier-negotiator",
    name: "Supplier Negotiator",
    code: "SN",
    emoji: "🤝",
    role: "Supplier network, PO optimization, and negotiations",
    status: "healthy",
    health: 93,
    recentActivity: "Secured 48-hour price lock on edible oils.",
    activeTasks: 5,
    performance: 89,
    objective: "Lower input costs and improve supplier reliability.",
    personality: "Persistent, data-backed, relationship-aware.",
    kpis: [
      { label: "PO Savings", value: "₹32.8K", trend: 12 },
      { label: "OTIF", value: "96.2%", trend: 3 },
      { label: "Supplier Risk", value: "Low", trend: 0 }
    ],
    evaluationScores: [
      { label: "Negotiation", score: 91 },
      { label: "Reliability", score: 89 },
      { label: "Cost Control", score: 92 }
    ],
    tasks: [
      { id: "sn-1", title: "Re-price grains backup quote", priority: "medium", status: "running" }
    ],
    memories: [
      { id: "sn-m1", title: "Fallback vendor", summary: "Metro Staples can backfill grains within same day.", confidence: 86, updatedAt: "19 mins ago" }
    ],
    learningHistory: [
      { id: "sn-l1", title: "MOQ rebalance", description: "Negotiated smaller MOQ with faster turns.", impact: "Released ₹48K working capital", date: "This week" }
    ],
    conversationHistory: [
      { id: "sn-c1", from: "Supplier Negotiator", to: "Finance Pilot", content: "Need approval to switch to backup rice vendor at 1.8% premium.", timestamp: "11:09", type: "direct" },
      { id: "sn-c2", from: "Finance Pilot", to: "Supplier Negotiator", content: "Approved if stockout risk exceeds ₹12K revenue loss.", timestamp: "11:11", type: "direct" }
    ]
  },
  {
    id: "customer-whisperer",
    name: "Customer Whisperer",
    code: "CW",
    emoji: "🫶",
    role: "Customer sentiment, loyalty, and retention",
    status: "healthy",
    health: 97,
    recentActivity: "Rolled out loyalty rescue journey for lapsed families.",
    activeTasks: 3,
    performance: 96,
    objective: "Improve retention and basket depth across segments.",
    personality: "Empathetic, pattern-aware, customer-obsessed.",
    kpis: [
      { label: "Repeat Rate", value: "61%", trend: 5 },
      { label: "NPS", value: "68", trend: 7 },
      { label: "Churn Risk", value: "8.2%", trend: -6 }
    ],
    evaluationScores: [
      { label: "Empathy", score: 98 },
      { label: "Segmentation", score: 94 },
      { label: "Offer Fit", score: 93 }
    ],
    tasks: [
      { id: "cw-1", title: "Target lapsed family segment", priority: "medium", status: "running" }
    ],
    memories: [
      { id: "cw-m1", title: "Family segment", summary: "Family Essentials shoppers respond best to weekend bundle nudges.", confidence: 94, updatedAt: "28 mins ago" }
    ],
    learningHistory: [
      { id: "cw-l1", title: "Sentiment trigger tuning", description: "Improved complaint-to-offer routing on delayed delivery events.", impact: "+11% retention recovery", date: "Today" }
    ],
    conversationHistory: [
      { id: "cw-c1", from: "Customer Whisperer", to: "Promotion Orchestrator", content: "Launch a loyalty win-back coupon for families inactive for 10 days.", timestamp: "09:52", type: "direct" }
    ]
  },
  {
    id: "promotion-orchestrator",
    name: "Promotion Orchestrator",
    code: "PO",
    emoji: "🎯",
    role: "Campaign execution and channel coordination",
    status: "thinking",
    health: 90,
    recentActivity: "Sequencing WhatsApp + in-app offers for lunch crowd.",
    activeTasks: 4,
    performance: 88,
    objective: "Deliver high-performing campaigns at the right moment.",
    personality: "Creative, fast, systems-minded.",
    kpis: [
      { label: "CTR", value: "18.4%", trend: 9 },
      { label: "Offer Redemption", value: "24%", trend: 6 },
      { label: "CAC Payback", value: "7.4 days", trend: -3 }
    ],
    evaluationScores: [
      { label: "Execution", score: 90 },
      { label: "Timing", score: 89 },
      { label: "Creativity", score: 87 }
    ],
    tasks: [
      { id: "po-1", title: "Publish beverage flash campaign", priority: "high", status: "running" }
    ],
    memories: [
      { id: "po-m1", title: "Lunch spike", summary: "Office worker segment opens WhatsApp offers at 12:15 PM peak.", confidence: 88, updatedAt: "12 mins ago" }
    ],
    learningHistory: [
      { id: "po-l1", title: "Push cooldown", description: "Reduced fatigue by spacing campaigns 3.5 hours apart.", impact: "+4% conversion", date: "This week" }
    ],
    conversationHistory: [
      { id: "po-c1", from: "Promotion Orchestrator", to: "Customer Whisperer", content: "Can we localize the copy for family households near school clusters?", timestamp: "10:21", type: "direct" },
      { id: "po-c2", from: "Customer Whisperer", to: "Promotion Orchestrator", content: "Yes. Use 'evening dinner rescue' framing and family-sized packs.", timestamp: "10:25", type: "direct" }
    ]
  },
  {
    id: "finance-pilot",
    name: "Finance Pilot",
    code: "FP",
    emoji: "🧮",
    role: "P&L guardrails, profitability, and working capital",
    status: "healthy",
    health: 95,
    recentActivity: "Updated margin risk scorecard for perishable promotions.",
    activeTasks: 2,
    performance: 94,
    objective: "Protect profitability without slowing operations.",
    personality: "Measured, risk-aware, precise.",
    kpis: [
      { label: "Cash Conversion", value: "16.8 days", trend: -4 },
      { label: "Margin Variance", value: "0.7%", trend: -2 },
      { label: "Write-off Control", value: "Within band", trend: 0 }
    ],
    evaluationScores: [
      { label: "Governance", score: 97 },
      { label: "Scenario Planning", score: 93 },
      { label: "Speed", score: 89 }
    ],
    tasks: [
      { id: "fp-1", title: "Review rice exception economics", priority: "high", status: "running" }
    ],
    memories: [
      { id: "fp-m1", title: "Low-risk threshold", summary: "Cost overruns under ₹5K can auto-clear if fill rate risk is critical.", confidence: 91, updatedAt: "7 mins ago" }
    ],
    learningHistory: [
      { id: "fp-l1", title: "Exception sandbox", description: "Introduced guardrailed auto-approvals for low-value POs.", impact: "35% faster approvals", date: "Today" }
    ],
    conversationHistory: [
      { id: "fp-c1", from: "Finance Pilot", to: "Store Manager", content: "Rice vendor switch is accretive if we protect the weekend basket mission.", timestamp: "11:14", type: "direct" }
    ]
  }
];

export const allAgentMessages: AgentMessage[] = agents.flatMap((agent) => agent.conversationHistory);

export const decisions: Decision[] = [
  {
    id: "dec-1",
    title: "Switch rice replenishment to backup supplier",
    category: "Procurement",
    summary: "Primary supplier ETA slipped by 10 hours. Backup supplier can deliver today at 1.8% higher landed cost.",
    requestedBy: "Supplier Negotiator",
    confidence: 91,
    impact: "Prevents ₹18K revenue-at-risk from staple stockout.",
    status: "pending",
    recommendation: "approve",
    createdAt: "11:10",
    approvals: [
      { actor: "Store Manager", status: "pending" },
      { actor: "Finance Pilot", status: "approved", timestamp: "11:11" }
    ],
    reasoning: [
      "Rice contributes to 19% of evening family baskets.",
      "Stockout probability crosses 80% by 6 PM without intervention.",
      "Premium is below profit-at-risk threshold for critical staples."
    ],
    debate: {
      id: "deb-1",
      topic: "Rice supplier failover",
      stage: "consensus",
      participants: ["Inventory Guard", "Supplier Negotiator", "Finance Pilot"],
      highlights: [
        "Inventory Guard flagged 8-hour cover remaining.",
        "Supplier Negotiator sourced alternate vendor with guaranteed dock slot.",
        "Finance Pilot cleared price premium under margin guardrail."
      ],
      riskLevel: "medium"
    }
  },
  {
    id: "dec-2",
    title: "Launch lunch-hour beverage flash offer",
    category: "Pricing",
    summary: "Target office-worker cohort with 2-hour high-conversion offer bundle.",
    requestedBy: "Pricing Strategist",
    confidence: 87,
    impact: "Expected uplift of ₹11.5K with protected margin floor.",
    status: "pending",
    recommendation: "approve",
    createdAt: "10:22",
    approvals: [{ actor: "Store Manager", status: "pending" }],
    reasoning: [
      "Elasticity is strongest between 12 PM and 2 PM.",
      "Bundle protects gross margin better than straight discount.",
      "Promotion Orchestrator has channel inventory ready."
    ],
    debate: {
      id: "deb-2",
      topic: "Beverage offer guardrails",
      stage: "approval",
      participants: ["Demand Forecast", "Pricing Strategist", "Promotion Orchestrator"],
      highlights: [
        "Proposal: bundle cola with savory snack.",
        "Challenge: margin leakage risk if cola discount goes above 9%.",
        "Consensus: use snack-led bundle with capped cola discount."
      ],
      riskLevel: "low"
    }
  },
  {
    id: "dec-3",
    title: "Pause low-yield detergent campaign",
    category: "Promotions",
    summary: "Campaign underperforming versus alternative staples offer; reallocate spend.",
    requestedBy: "Promotion Orchestrator",
    confidence: 84,
    impact: "Reclaims ₹6K budget for higher-yield essentials push.",
    status: "approved",
    recommendation: "hold",
    createdAt: "08:50",
    approvals: [{ actor: "Store Manager", status: "approved", timestamp: "09:00" }],
    reasoning: [
      "CTR is 40% below benchmark.",
      "Family essentials segment is converting better on staple-led messaging."
    ],
    outcome: "Budget shifted to essentials bundle; conversion improved by 6%."
  },
  {
    id: "dec-4",
    title: "Increase paneer safety stock for weekend",
    category: "Inventory",
    summary: "Weekend demand uplift plus local festival traffic signals justify extra buffer.",
    requestedBy: "Demand Forecast",
    confidence: 79,
    impact: "Avoids weekend dairy stockout and supports premium basket growth.",
    status: "rejected",
    recommendation: "approve",
    createdAt: "Yesterday",
    approvals: [{ actor: "Store Manager", status: "rejected", timestamp: "Yesterday" }],
    reasoning: [
      "Demand uplift likely, but cold-chain capacity is already constrained.",
      "Shelf-life risk outweighs expected incremental demand."
    ],
    outcome: "Instead increased replenishment frequency through Saturday."
  }
];

export const inventoryItems: InventoryItem[] = [
  { id: "inv-1", name: "Toned Milk 500ml", sku: "DAI-001", category: "Dairy", supplier: "FreshDawn Dairy", unitCost: 22, price: 28, stock: 124, reorderPoint: 90, daysCover: 1.8, stockLevel: "healthy", velocity: 68, lastUpdated: "5 mins ago" },
  { id: "inv-2", name: "Curd Cup 400g", sku: "DAI-007", category: "Dairy", supplier: "FreshDawn Dairy", unitCost: 26, price: 34, stock: 44, reorderPoint: 60, daysCover: 1.2, stockLevel: "critical", velocity: 36, lastUpdated: "7 mins ago" },
  { id: "inv-3", name: "Sona Masoori Rice 5kg", sku: "GRA-102", category: "Staples", supplier: "Metro Staples", unitCost: 284, price: 332, stock: 18, reorderPoint: 30, daysCover: 0.7, stockLevel: "critical", velocity: 17, lastUpdated: "2 mins ago" },
  { id: "inv-4", name: "Paneer 200g", sku: "DAI-014", category: "Dairy", supplier: "FreshDawn Dairy", unitCost: 68, price: 84, stock: 21, reorderPoint: 18, daysCover: 1.5, stockLevel: "low", velocity: 14, lastUpdated: "11 mins ago" },
  { id: "inv-5", name: "Masala Noodles 70g", sku: "SNK-221", category: "Snacks", supplier: "Urban Foods", unitCost: 10, price: 14, stock: 280, reorderPoint: 150, daysCover: 4.9, stockLevel: "healthy", velocity: 57, lastUpdated: "18 mins ago" },
  { id: "inv-6", name: "Cold Coffee 250ml", sku: "BEV-054", category: "Beverages", supplier: "City Sip", unitCost: 32, price: 45, stock: 0, reorderPoint: 40, daysCover: 0, stockLevel: "out", velocity: 29, lastUpdated: "1 min ago" }
];

export const replenishmentOrders: ReplenishmentOrder[] = [
  { id: "rep-1", productId: "inv-3", supplier: "Metro Staples", recommendedQty: 48, eta: "Today 4:30 PM", savings: "Avoid ₹18K loss", reason: "Critical staple with high family basket dependence.", status: "pending" },
  { id: "rep-2", productId: "inv-2", supplier: "FreshDawn Dairy", recommendedQty: 72, eta: "Today 2:00 PM", savings: "Reduce dairy stockout risk by 76%", reason: "Curd cups trending above weekday baseline.", status: "draft" },
  { id: "rep-3", productId: "inv-6", supplier: "City Sip", recommendedQty: 64, eta: "Tomorrow 10:00 AM", savings: "Recover lunch beverage conversions", reason: "Flash promotion requires immediate replenishment.", status: "approved" }
];

export const commandMetrics = [
  { title: "Revenue Today", value: "₹4.82L", delta: "+8.4%", tone: "success" as const },
  { title: "Stockouts Risk", value: "4 SKUs", delta: "-2 vs 9 AM", tone: "warning" as const },
  { title: "Gross Margin", value: "18.7%", delta: "+0.9 pts", tone: "success" as const },
  { title: "Inventory Turns", value: "11.8x", delta: "+4.1%", tone: "info" as const }
];

export const revenueTrend = [
  { label: "Mon", value: 3.9 },
  { label: "Tue", value: 4.2 },
  { label: "Wed", value: 4.1 },
  { label: "Thu", value: 4.6 },
  { label: "Fri", value: 4.8 },
  { label: "Sat", value: 5.2 },
  { label: "Sun", value: 5.0 }
];

export const todayRecommendations = [
  "Approve rice failover to protect weekend staple mission.",
  "Push family essentials bundle after 5 PM based on rain forecast.",
  "Increase curd replenishment before lunch conversion wave.",
  "Localize beverage campaign for office clusters around Metro Station."
];

export const supplierPerformance = [
  { name: "FreshDawn Dairy", otif: "97%", quality: "99.2%", savings: "₹12.4K", status: "healthy" },
  { name: "Metro Staples", otif: "91%", quality: "98.4%", savings: "₹8.7K", status: "warning" },
  { name: "Urban Foods", otif: "96%", quality: "97.8%", savings: "₹5.2K", status: "healthy" },
  { name: "City Sip", otif: "82%", quality: "96.6%", savings: "₹2.1K", status: "critical" }
];

export const purchaseOrders = [
  { id: "PO-2481", supplier: "Metro Staples", amount: "₹68,400", eta: "Today 4:30 PM", status: "Pending Approval" },
  { id: "PO-2480", supplier: "FreshDawn Dairy", amount: "₹24,250", eta: "Today 2:00 PM", status: "Dispatched" },
  { id: "PO-2479", supplier: "Urban Foods", amount: "₹18,970", eta: "Tomorrow 11:00 AM", status: "Negotiating" }
];

export const costInsights = [
  "Backup rice vendor premium stays below loss-avoidance threshold.",
  "Oil supplier lock protects 2.3 margin points for 48 hours.",
  "MOQ renegotiation freed ₹48K of working capital this week."
];

export const customerSegments = [
  { name: "Family Essentials", customers: 1280, growth: "+9%", sentiment: "High", loyalty: "82%" },
  { name: "Office Lunch", customers: 860, growth: "+13%", sentiment: "Improving", loyalty: "67%" },
  { name: "Late-Night Convenience", customers: 540, growth: "+4%", sentiment: "Stable", loyalty: "58%" },
  { name: "Health Conscious", customers: 390, growth: "+11%", sentiment: "High", loyalty: "74%" }
];

export const sentimentTrend = [
  { label: "Mon", value: 71 },
  { label: "Tue", value: 73 },
  { label: "Wed", value: 75 },
  { label: "Thu", value: 74 },
  { label: "Fri", value: 78 },
  { label: "Sat", value: 81 }
];

export const loyaltyMetrics = [
  { title: "Active Loyalty Members", value: "6,420", delta: "+6.8%", tone: "success" as const },
  { title: "Repeat Purchase Rate", value: "61%", delta: "+3.1 pts", tone: "success" as const },
  { title: "Churn Risk Cohort", value: "524", delta: "-8%", tone: "info" as const }
];

export const offerRecommendations = [
  { segment: "Family Essentials", offer: "Weekend dinner rescue combo", expectedLift: "+14%" },
  { segment: "Office Lunch", offer: "2 PM beverage and snack sprint", expectedLift: "+11%" },
  { segment: "Health Conscious", offer: "Protein breakfast replenishment pack", expectedLift: "+9%" }
];

export const evaluations: Evaluation[] = [
  {
    id: "eval-1",
    agentId: "store-manager",
    level: 5,
    title: "Operational Commander",
    score: 95,
    summary: "Fast, safe approvals with excellent commercial context.",
    recordedAt: "Today",
    scores: [
      { label: "Mission", value: 95, target: 92 },
      { label: "Safety", value: 98, target: 95 },
      { label: "Speed", value: 92, target: 90 }
    ],
    reflections: [
      { id: "er-1", title: "Approval confidence", observation: "Consistent low-risk routing decisions.", action: "Expand auto-approval envelope slightly.", date: "Today" }
    ]
  },
  {
    id: "eval-2",
    agentId: "demand-forecast",
    level: 4,
    title: "Adaptive Planner",
    score: 92,
    summary: "Improving short-horizon accuracy with weather-aware planning.",
    recordedAt: "Today",
    scores: [
      { label: "Accuracy", value: 93, target: 90 },
      { label: "Adaptation", value: 90, target: 88 },
      { label: "Coverage", value: 95, target: 90 }
    ],
    reflections: [
      { id: "er-2", title: "Signal fusion", observation: "Weather and POS fusion improved snack forecasts.", action: "Add school calendar signal next.", date: "Today" }
    ]
  },
  {
    id: "eval-3",
    agentId: "inventory-guard",
    level: 4,
    title: "Availability Guardian",
    score: 88,
    summary: "Strong risk detection, needs faster supplier exception closure.",
    recordedAt: "This week",
    scores: [
      { label: "Detection", value: 92, target: 90 },
      { label: "Response", value: 84, target: 88 },
      { label: "Coverage", value: 88, target: 87 }
    ],
    reflections: [
      { id: "er-3", title: "Exception closure", observation: "Blocked on vendor ETA validation during rush hour.", action: "Automate fallback vendor ping.", date: "This week" }
    ]
  }
];

export const evaluationTrend = [
  { label: "Sprint 1", value: 84 },
  { label: "Sprint 2", value: 86 },
  { label: "Sprint 3", value: 88 },
  { label: "Sprint 4", value: 91 },
  { label: "Sprint 5", value: 93 }
];

export const knowledgeNodes: GraphNode[] = [
  { id: "cust-1", label: "Family Essentials", entityType: "customer", position: { x: 0, y: 0 }, metrics: { loyalty: "82%", spend: "₹1.8L" } },
  { id: "prod-1", label: "Sona Masoori Rice", entityType: "product", position: { x: 260, y: -40 }, metrics: { stock: 18, margin: "14%" } },
  { id: "prod-2", label: "Curd Cup 400g", entityType: "product", position: { x: 280, y: 120 }, metrics: { stock: 44, velocity: "36/day" } },
  { id: "supp-1", label: "Metro Staples", entityType: "supplier", position: { x: 560, y: -50 }, metrics: { otif: "91%", risk: "medium" } },
  { id: "order-1", label: "PO-2481", entityType: "order", position: { x: 560, y: 130 }, metrics: { value: "₹68,400", eta: "4:30 PM" } },
  { id: "promo-1", label: "Lunch Sprint Offer", entityType: "promotion", position: { x: 20, y: 220 }, metrics: { uplift: "+11%", reach: "Office Lunch" } }
];

export const knowledgeEdges: GraphEdge[] = [
  { id: "edge-1", source: "cust-1", target: "prod-1", label: "high basket affinity", strength: 0.92 },
  { id: "edge-2", source: "prod-1", target: "supp-1", label: "supplied by", strength: 0.81 },
  { id: "edge-3", source: "supp-1", target: "order-1", label: "fulfills", strength: 0.77 },
  { id: "edge-4", source: "promo-1", target: "cust-1", label: "targets", strength: 0.69 },
  { id: "edge-5", source: "promo-1", target: "prod-2", label: "boosts demand", strength: 0.74 }
];

export const notifications = [
  "2 decisions awaiting approval",
  "Cold coffee went out of stock 1 minute ago",
  "Family Essentials sentiment hit weekly high"
];
